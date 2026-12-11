"""Check editable draw.io page structure and an optional PNG export per page."""

import argparse
import base64
import math
import struct
import sys
import zlib
from pathlib import Path
from urllib.parse import unquote
from xml.etree import ElementTree as ET


PNG_SIGNATURE = b'\x89PNG\r\n\x1a\n'
PNG_DEPTHS = {0: {1, 2, 4, 8, 16}, 2: {8, 16}, 3: {1, 2, 4, 8}, 4: {8, 16}, 6: {8, 16}}
PNG_CHANNELS = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}
ADAM7_PASSES = ((0, 0, 8, 8), (4, 0, 8, 8), (0, 4, 4, 8), (2, 0, 4, 4),
                (0, 2, 2, 4), (1, 0, 2, 2), (0, 1, 1, 2))


def page_model(page):
    model = page.find('mxGraphModel')
    if model is not None:
        return model

    # Native compressed pages use URL-encoding, raw DEFLATE, then Base64.
    encoded = ''.join((page.text or '').split())
    if not encoded:
        raise ValueError('missing mxGraphModel')
    compressed = base64.b64decode(encoded, validate=True)
    decoded = zlib.decompress(compressed, wbits=-zlib.MAX_WBITS).decode('utf-8')
    return ET.fromstring(unquote(decoded, errors='strict'))


def check_page(model):
    root = model.find('root')
    if model.tag != 'mxGraphModel' or root is None:
        raise ValueError('missing mxGraphModel root')

    cells = {}
    for entry in root:
        cell = entry if entry.tag == 'mxCell' else entry.find('mxCell')
        if cell is None:
            raise ValueError(f'unsupported graph entry {entry.tag!r}')
        # draw.io object wrappers can own the effective cell ID.
        cell_id = entry.get('id') or cell.get('id')
        if not cell_id or cell_id in cells:
            raise ValueError(f'missing or duplicate cell ID {cell_id!r}')
        cells[cell_id] = cell

    roots = [cell_id for cell_id, cell in cells.items() if cell.get('parent') is None]
    if len(roots) != 1 or any(cells[roots[0]].get(kind) == '1' for kind in ('vertex', 'edge')):
        raise ValueError('expected one graph root and a parent for every other cell')

    resolved = set(roots)
    for cell_id in cells:
        trail = set()
        current = cell_id
        while current not in resolved:
            if current in trail:
                raise ValueError(f'cyclic parent chain at cell {current!r}')
            if current not in cells:
                raise ValueError(f'missing parent cell {current!r}')
            trail.add(current)
            current = cells[current].get('parent')
        resolved.update(trail)

    edges = {cell_id: cell for cell_id, cell in cells.items() if cell.get('edge') == '1'}
    vertices = {cell_id for cell_id, cell in cells.items()
                if cell.get('vertex') == '1' and cell_id not in edges}
    if not vertices:
        raise ValueError('expected editable vertices')

    for cell_id, edge in edges.items():
        for endpoint in ('source', 'target'):
            vertex_id = edge.get(endpoint)
            if vertex_id not in vertices:
                raise ValueError(f'connector {cell_id!r} has missing or invalid {endpoint} {vertex_id!r}')
            geometry = cells[vertex_id].find('mxGeometry')
            if geometry is None:
                raise ValueError(f'connected vertex {vertex_id!r} has no geometry')
            dimensions = (float(geometry.get(axis, '0')) for axis in ('width', 'height'))
            if not all(math.isfinite(value) and value > 0 for value in dimensions):
                raise ValueError(f'connected vertex {vertex_id!r} has invalid geometry')


def check_drawio(path):
    if not path.is_file():
        raise ValueError(f'{path}: source file not found')
    root = ET.parse(path).getroot()
    if root.tag == 'mxGraphModel':
        check_page(root)
        return ['Page 1']
    if root.tag != 'mxfile' or not root.findall('diagram'):
        raise ValueError('expected an mxfile with diagram pages or a single mxGraphModel')

    names = []
    for index, page in enumerate(root.findall('diagram'), start=1):
        name = page.get('name') or f'Page {index}'
        try:
            check_page(page_model(page))
        except (ValueError, ET.ParseError, zlib.error) as error:
            raise ValueError(f'page {index} ({name!r}): {error}') from error
        names.append(name)
    return names


def png_chunks(data):
    offset = len(PNG_SIGNATURE)
    while offset + 12 <= len(data):
        length, kind = struct.unpack_from('>I4s', data, offset)
        end = offset + 8 + length
        if end + 4 > len(data):
            break
        expected_crc, = struct.unpack_from('>I', data, end)
        if zlib.crc32(data[offset + 4:end]) != expected_crc:
            raise ValueError(f'invalid PNG checksum for {kind!r}')
        if kind == b'IEND' and (length or end + 4 != len(data)):
            raise ValueError('invalid PNG end chunk')
        yield kind, data[offset + 8:end]
        if kind == b'IEND':
            return
        offset = end + 4
    raise ValueError('truncated PNG or missing IEND')


def png_image_size(width, height, bits, interlaced):
    if not interlaced:
        return (((width * bits + 7) // 8) + 1) * height
    size = 0
    for x, y, step_x, step_y in ADAM7_PASSES:
        columns = (width - x + step_x - 1) // step_x
        rows = (height - y + step_y - 1) // step_y
        if columns > 0 and rows > 0:
            size += (((columns * bits + 7) // 8) + 1) * rows
    return size


def check_png(path):
    if not path.is_file():
        raise ValueError('PNG file not found')
    data = memoryview(path.read_bytes())
    if data[:len(PNG_SIGNATURE)] != PNG_SIGNATURE:
        raise ValueError('invalid PNG signature')
    chunks = png_chunks(data)
    kind, header = next(chunks)
    if kind != b'IHDR' or len(header) != 13:
        raise ValueError('PNG must begin with a 13-byte IHDR')
    width, height, depth, colour, compression, filtering, interlaced = struct.unpack('>IIBBBBB', header)
    if not (0 < width < 2**31 and 0 < height < 2**31 and depth in PNG_DEPTHS.get(colour, ())
            and compression == filtering == 0 and interlaced in (0, 1)):
        raise ValueError('invalid PNG dimensions or header fields')

    expected_size = png_image_size(width, height, depth * PNG_CHANNELS[colour], interlaced)
    decoder = zlib.decompressobj()
    actual_size = 0
    previous = b'IHDR'
    seen_data = seen_palette = False
    for kind, chunk in chunks:
        if kind == b'IHDR':
            raise ValueError('duplicate PNG header')
        if kind == b'PLTE':
            if seen_palette or seen_data or colour in (0, 4) or len(chunk) % 3 or not 0 < len(chunk) <= 768:
                raise ValueError('invalid PNG palette')
            seen_palette = True
        if kind == b'IDAT':
            if seen_data and previous != b'IDAT':
                raise ValueError('PNG image data chunks must be consecutive')
            seen_data = True
            # Stream expanded data in bounded pieces, even if its stated dimensions are wrong.
            pending = chunk
            while pending:
                actual_size += len(decoder.decompress(pending, 65536))
                if actual_size > expected_size or decoder.unused_data:
                    raise ValueError('invalid PNG image data size')
                pending = decoder.unconsumed_tail
        previous = kind
    if not decoder.eof or actual_size != expected_size or (colour == 3 and not seen_palette):
        raise ValueError('missing or invalid PNG image data')
    return width, height


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path, help='Editable .drawio source')
    parser.add_argument('--png', type=Path, action='append', default=[], help='PNG for the next page, in source order')
    args = parser.parse_args()

    try:
        pages = check_drawio(args.source)
        if args.png and len(args.png) != len(pages):
            raise ValueError(f'expected {len(pages)} PNG export(s), received {len(args.png)}')
        if len({path.resolve() for path in args.png}) != len(args.png):
            raise ValueError('each page needs its own PNG export')
        for name, path in zip(pages, args.png):
            try:
                width, height = check_png(path)
            except (OSError, ValueError, zlib.error) as error:
                raise ValueError(f'{path} for {name!r}: {error}') from error
            print(f'{name}: {width} x {height} PNG')
    except (OSError, ValueError, ET.ParseError, zlib.error) as error:
        print(f'FAIL: {error}', file=sys.stderr)
        return 1

    print(f'PASS: draw.io structure for {len(pages)} page(s) and {len(args.png)} PNG export(s) checked.')
    print('Visual legibility and correspondence between source pages and PNGs require inspection.')
    return 0


if __name__ == '__main__':
    sys.exit(main())

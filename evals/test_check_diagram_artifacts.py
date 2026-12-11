"""Synthetic tests for the draw.io and PNG artifact checker."""

import base64
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib
from pathlib import Path
from urllib.parse import quote


CHECKER = (Path(__file__).resolve().parents[1] / '.agents' / 'skills'
           / 'create-architecture-diagram' / 'scripts' / 'check_artifacts.py')
GRAPH = '''<mxGraphModel><root>
<mxCell id="0"/><mxCell id="1" parent="0"/>
<mxCell id="client" vertex="1" parent="1"><mxGeometry width="100" height="60" as="geometry"/></mxCell>
<object id="api" label="API"><mxCell vertex="1" parent="1">
  <mxGeometry x="180" width="100" height="60" as="geometry"/>
</mxCell></object>
<mxCell id="request" edge="1" parent="1" source="client" target="api">
  <mxGeometry relative="1" as="geometry"/>
</mxCell>
</root></mxGraphModel>'''


def compressed_page(graph):
    compressor = zlib.compressobj(wbits=-zlib.MAX_WBITS)
    encoded = quote(graph, safe="!'()*~").encode('utf-8')
    return base64.b64encode(compressor.compress(encoded) + compressor.flush()).decode('ascii')


def png_chunk(kind, data):
    return struct.pack('>I', len(data)) + kind + data + struct.pack('>I', zlib.crc32(kind + data))


def png_bytes(width=1, height=1, image_data=None):
    header = struct.pack('>IIBBBBB', width, height, 8, 6, 0, 0, 0)
    if image_data is None:
        image_data = zlib.compress(bytes((width * 4 + 1) * height))
    midpoint = len(image_data) // 2
    return (b'\x89PNG\r\n\x1a\n' + png_chunk(b'IHDR', header)
            + png_chunk(b'IDAT', image_data[:midpoint]) + png_chunk(b'IDAT', image_data[midpoint:])
            + png_chunk(b'IEND', b''))


class CheckDiagramArtifactsTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.directory = Path(temporary.name)

    def write(self, name, content):
        path = self.directory / name
        if isinstance(content, str):
            path.write_text(content, encoding='utf-8')
        else:
            path.write_bytes(content)
        return path

    def source(self, *models):
        pages = ''.join(f'<diagram id="p{index}" name="View {index}">{model}</diagram>'
                        for index, model in enumerate(models, start=1))
        return self.write('example.drawio', f'<mxfile>{pages}</mxfile>')

    def run_checker(self, source, *previews):
        command = [sys.executable, str(CHECKER), str(source)]
        for preview in previews:
            command.extend(('--png', str(preview)))
        return subprocess.run(command, capture_output=True, text=True, check=False)

    def assert_rejected(self, result, explanation):
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn(explanation, result.stderr)

    def test_single_page_and_valid_png(self):
        image = self.write('view.png', png_bytes(500, 400))
        result = self.run_checker(self.source(GRAPH), image)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('View 1: 500 x 400 PNG', result.stdout)
        self.assertIn('require inspection', result.stdout)

    def test_source_only_and_raw_graph_model(self):
        model = self.write('graph.drawio', GRAPH)
        result = self.run_checker(model)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('1 page(s) and 0 PNG export(s)', result.stdout)

    def test_context_page_can_have_no_connectors(self):
        graph = GRAPH.split('<object id="api"', 1)[0] + '</root></mxGraphModel>'
        result = self.run_checker(self.source(graph))
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_multiple_pages_with_native_compression(self):
        model = self.source(GRAPH, compressed_page(GRAPH))
        first = self.write('overview.png', png_bytes(10, 11))
        second = self.write('detail.png', png_bytes(20, 21))
        result = self.run_checker(model, first, second)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('View 1: 10 x 11 PNG', result.stdout)
        self.assertIn('View 2: 20 x 21 PNG', result.stdout)

    def test_png_count_and_missing_or_duplicate_paths(self):
        model = self.source(GRAPH, GRAPH)
        image = self.write('first.png', png_bytes())
        self.assert_rejected(self.run_checker(model, image), 'expected 2 PNG export(s)')
        self.assert_rejected(self.run_checker(model, image, image), 'own PNG export')
        self.assert_rejected(self.run_checker(model, image, self.directory / 'missing.png'), 'PNG file not found')

    def test_invalid_graphs(self):
        cases = (
            (GRAPH.replace('target="api"', 'target="missing"'), 'invalid target'),
            (GRAPH.replace('source="client" ', ''), 'invalid source'),
            (GRAPH.replace('id="1" parent="0"', 'id="1" parent="missing"'), 'missing parent cell'),
            (GRAPH.replace('id="1" parent="0"', 'id="1" parent="api"'), 'cyclic parent chain'),
            (GRAPH.replace('id="api" label=', 'id="client" label='), 'duplicate cell ID'),
            ('<mxGraphModel><root><mxCell id="0"/></root></mxGraphModel>', 'editable vertices'),
            ('invalid Base64', 'page 1'),
        )
        for graph, explanation in cases:
            with self.subTest(explanation=explanation):
                self.assert_rejected(self.run_checker(self.source(graph)), explanation)

    def test_invalid_source_xml(self):
        source = self.write('invalid.drawio', '<mxfile><diagram>')
        self.assert_rejected(self.run_checker(source), 'no element found')

    def test_invalid_pngs(self):
        model = self.source(GRAPH)
        valid = png_bytes()
        broken_checksum = valid[:29] + bytes([valid[29] ^ 1]) + valid[30:]
        cases = (
            (b'fake PNG file', 'invalid PNG signature'),
            (valid[:-2], 'truncated PNG'),
            (broken_checksum, 'invalid PNG checksum'),
            (png_bytes(width=0), 'invalid PNG dimensions'),
            (png_bytes(image_data=zlib.compress(bytes(4))), 'invalid PNG image data'),
            (png_bytes(image_data=b'invalid compressed data'), 'Error'),
        )
        for data, explanation in cases:
            with self.subTest(explanation=explanation):
                image = self.write('invalid.png', data)
                self.assert_rejected(self.run_checker(model, image), explanation)


if __name__ == '__main__':
    unittest.main()

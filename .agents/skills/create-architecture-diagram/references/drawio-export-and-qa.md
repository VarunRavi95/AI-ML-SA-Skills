# Draw.io creation, export, and verification

## Build the editable source

- Give each page a clear name and each component, boundary, and connector a stable ID. Use native `mxCell` vertices, groups, edges with real `source` and `target` IDs, and editable text. Keep legend and context elements distinct from the operational flow. Use arrows and short action or protocol labels where direction or meaning would otherwise be unclear.
- Use a grid or alignment guides. Put the main flow in one direction and reserve space for returning or secondary paths. Place boundary headings away from connector entry and exit lanes. Leave room for connector and external icon labels. Prefer adding space or splitting a congested view before scaling down type.
- Load `get_drawio_reference` in XML format before the first diagram. Use `create_diagram` with `xml` on each named view, following the live tool schema. If the plugin returns XML, check its IDs, content, and resolved styles before using it as the page model. Use concrete draw.io styles in the saved source, including the resolved stencil styles for icons. If only a preview or edit link is available, persist the authored XML and verify it in the native editor. Include an edit link when the plugin provides one.
- Package the final models as a single `.drawio` file with a named `<diagram>` for each page. Use the user's authorized destination. For a revision, baseline page order and IDs, edit a copy unless the user authorized in-place replacement, and compare untouched pages and unaffected cell IDs before handoff.

## Provider icons

When icons are requested, use `search_shapes` with provider and exact service or product terms. Verify the title and stencil namespace or asset identity. A familiar symbol, fuzzy title match, or same product name in another provider's library is insufficient. AWS, Azure, and GCP service icons must match the service drawn. For SaaS products such as Databricks or Snowflake, match the product and keep its hosting or trust boundary explicit in the architecture.

Prefer a verified native stencil. When one is unavailable, use a verified official vendor asset if its use is permitted and it renders reliably in the reopened source and PNG. Prefer an embedded asset to avoid dependence on a remote URL. Otherwise use a neutral shape with the exact service label and disclose the icon gap. If the user requires official icons only, pause for a qualifying asset or a changed requirement before delivering an affected page as final.

## Export the matching PNG files

Export from the final `.drawio` using an available draw.io Desktop CLI. Check the installed CLI help before use. For example, in PowerShell with an executable and source/output paths already resolved:

```powershell
& $drawioExecutable --export --format png --page-index 1 --scale 2 --border 20 --output $pngPath $sourcePath
```

Use a one-based CLI page index. Export each page separately in source document order with a light background, a small margin, and enough resolution to read the labels. Name the single-page image `<name>.png`. For multiple pages use `<name>-01-<page-slug>.png`, `<name>-02-<page-slug>.png`, and so on. Wait for the exporter to finish, then verify the exit status and output files.

If the CLI is unavailable, use the authorized draw.io editor's PNG export from the same final source. Follow the active editor or connector's supported download and page selection controls. Export the whole selected page view, not a selected cell subset. An edit link or screenshot does not replace the PNG. If export is blocked on every available authorized draw.io surface, return the editable source if verified and state the export blocker.

## Verify before handoff

Run the bundled [checker](../scripts/check_artifacts.py) with the `.drawio` followed by one `--png` argument per page in document order. Resolve the checker path relative to the installed skill directory. Source-only mode is useful for structural preflight.

```text
python path/to/check_artifacts.py architecture.drawio --png architecture-01-overview.png --png architecture-02-detail.png
```

Reopen the exact `.drawio` in draw.io. Verify editable components, labels, connectors, page names, boundaries, and provider icons. Open the exact PNGs and inspect every page at normal viewing size. Check that the page matches the source, all intended content is visible, headers and labels are readable, arrows have clear endpoints and direction, and no text overlaps or clips. Confirm that unintended intersections do not obscure the flow. The structural checker verifies file structure. Visual equivalence, layout, and rendered icon fidelity require inspection. Fix issues in the source, export the affected pages again, and repeat both checks.

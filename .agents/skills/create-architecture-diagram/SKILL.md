---
name: create-architecture-diagram
description: "Create or revise editable draw.io architecture diagrams and matching PNGs from approved designs, with accurate provider icons when requested and visual verification."
---

# Create Architecture Diagram

## Inputs

Read the approved architecture or the components, boundaries, and flows explicitly confirmed by the user. Use the latest approved scope version when an opportunity context is available. Note the intended audience, requested view, icon requirements, and output location. For a revision, read the original `.drawio` file and identify the affected pages and cells.

## Workflow

1. **Confirm the design.** Use the supplied approval and feasibility evidence. If the request contains only requirements or needs a material design decision, route to the relevant architecture specialist and obtain approval of the design before rendering. Preserve existing provider, service, data, security, and approval decisions. Verify unresolved material capability claims against primary sources where possible. Resolve conflicting or unsupported critical flows before delivery.
2. **Map the flow.** Identify the components and groups, then check each connection for valid endpoints, direction, and interaction type. Confirm material trust-boundary crossings, identity, and network paths against the design. Add failure or recovery paths only when they are in scope. Distinguish deliberately unconnected context or legend items from missing connections.
3. **Lay out the view.** Arrange the main path left to right or top to bottom. Leave space for connector lanes and labels. Use directional arrows, consistent sizing, and meaningful boundaries. Split a dense diagram into named overview and detail pages before shrinking labels. Use neutral shapes by default and follow the provider-icon policy in the reference when icons are requested.
4. **Create and verify.** Follow the [draw.io export and QA reference](references/drawio-export-and-qa.md) to create native editable XML with the built-in draw.io plugin, export each PNG from the final `.drawio`, and run the artifact checker. Reopen the editable source and inspect every exported PNG. Fix and re-export any page with clipped or overlapping text, misleading connectors, broken icons, or unreadable labels.

## Deliverables

Provide `<name>.drawio` and `<name>.png` for one page. For multiple named pages, provide one `.drawio` and one numbered PNG per page in document order. Link to the actual files and disclose any icon substitution or incomplete verification. If a renderer or connection blocks a required output, return the verified artifacts available and identify the missing output and blocker.

## Quality gate

- The diagram reflects the approved design and material connections are technically feasible within that scope.
- Native cells, linked arrows, editable labels, and page names survive reopening the source. In a revision, stable IDs and untouched pages are preserved.
- Each PNG comes from the corresponding page in the delivered source and is legible at normal viewing size. Labels fit their intended elements, arrows are clear, and text has room around it.
- Requested icons match the exact provider and service or product. Disclose each neutral fallback. A strict official-icons requirement needs a qualifying asset or an explicit change to that requirement.

## Example invocation

Use `$create-architecture-diagram` on this approved Azure data platform design. Show the ingestion and serving flow, use the exact provider and product icons where available, and return the editable `.drawio` and matching PNG.

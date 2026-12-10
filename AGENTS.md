# AGENTS.md — Notes Version 3 (portable)

Read this file, index.json and relevant Markdown before editing. Only user-approved additions or revisions authorize writes. Keep the library simple.

## Architecture
Markdown notes are authoritative; index.json holds version 3, subjects and documents arrays. Each entry has title, file and (subjects only) anchor; preserve legacyHref when present. template.html is the shared interface and renderer. build.py embeds metadata and all Markdown into index.html, the generated portable library. Never manually edit generated index.html alone. No server, network, external dependencies or per-topic HTML needed. Versions 1 and 2 are preserved on version-1 and version-2 branches.

## Workflow
1. Decide whether to extend an existing note or create a distinct Markdown document. Use lowercase hyphenated root filenames, headings, paragraphs, lists, simple links, bold, italic and inline code. The renderer is not full CommonMark. Preserve evidence caveats and never invent citations.
2. Update index.json with one document entry and useful subject entries. Avoid duplicates; preserve existing titles, paths and anchors. Heading IDs: lowercase ASCII, remove punctuation except hyphens, replace each space with a hyphen. Cross-note links use relative Markdown filenames and optional anchors.
3. Run python build.py from repository root, or reproduce its embedding exactly if only connector access is available. Commit regenerated index.html with source changes. Validate paths, anchors, duplicates, JavaScript syntax, and absence of external fetches. Test offline opening, view toggles, favorite persistence, links and phone behavior when possible; report tests not performed.
4. Report changes, counts, commits and blockers. Use current SHAs and preserve unrelated material.

## Interface contract
Subjects and Document titles views, populated letters only, ☆ unselected and * selected, Favorites only filter. Keep notes-index-view and notes-favorites localStorage keys. Preserve Version 2 favorite identifiers (section ID + | + reader.html?file=encoded filename plus optional #anchor + | + title) even though navigation now uses #note=filename&section=anchor. Keep Version 1 legacyHref migration. Storage may be unavailable in local file viewers; never promise cross-origin or cross-device persistence. Do not commit personal favorites.

## Usage
Open generated index.html in a JavaScript-capable browser or local HTML viewer. iOS Files preview may disable scripts or storage; actual iPhone testing is required. No public hosting without permission.

Typical prompt: Read AGENTS.md in my Notes repository and add this discussion to the index.

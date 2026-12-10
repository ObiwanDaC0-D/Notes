# AGENTS.md — Notes Version 2

## Purpose
A simple personal knowledge library. Read this file, index.json, and relevant Markdown before editing. Only user-approved requests to add or revise notes authorize repository changes.

## Architecture
- index.html: alphabetical navigation, view toggle, favorites.
- index.json: authoritative metadata, version: 2, subjects and documents arrays.
- reader.html: shared Markdown renderer.
- Root-level topic-slug.md: authoritative note content; no per-topic HTML.
- AGENTS.md: workflow; README.md: launch instructions and version history.
- version-1 branch: preserved previous architecture.

Keep root-level Markdown filenames lowercase and hyphen-separated. Each index entry has title, file, and (for subjects) anchor; migrated entries also have legacyHref, which must be preserved. Document entries omit anchor. The reader URL is reader.html?file=topic-slug.md#heading-id. Heading IDs use lowercase ASCII, remove punctuation except hyphens, replace each space with a hyphen. Preserve existing headings/IDs and avoid duplicates. Use Markdown headings, paragraphs, ordered/unordered lists, simple links, bold, italic and inline code; the lightweight renderer is not a full CommonMark implementation. Extend and test it if richer formatting is explicitly needed. Cross-note links use relative .md filenames and optional anchors.

## Workflow
1. Inspect current files and decide whether to extend a related note or create a new one.
2. Write coherent Markdown with title, internal contents links, sections, related links, evidence limits and caveats. Distinguish research questions from established findings; never invent citations.
3. Update index.json: add one document entry per note and useful subject entries pointing to actual headings. Avoid duplicate entries. Sort alphabetically; UI also sorts dynamically and hides empty letter categories.
4. Preserve unrelated entries and existing titles/file/anchor/legacyHref values so favorites survive. Do not edit index.html for routine content additions.
5. Validate JSON, all changed paths and anchors, duplicate IDs and entries, internal links and JS syntax if changed. Browser-test view toggle, favorites, filtering, persistence, rendering and direct anchors when available. Report unperformed tests.
6. Commit with current SHAs, creating notes before metadata. Report actual counts, links, decisions and blockers.

## Interface contract
Maintain subject/document views, only populated letters, ☆ for unselected and literal * for favorites, Favorites only filter, and browser-local storage keys notes-index-view and notes-favorites. Favorite keys are section ID + "|" + reader href + "|" + title. Preserve legacyHref migration for Version 1. Storage is origin-specific: file:// favorites may not transfer to localhost; do not promise cross-origin or cross-device synchronization. Never commit personal favorites.

## Running
Serve the repository over HTTP, e.g. python -m http.server 8000 from the repository root, then open http://localhost:8000/. No internet connection is needed for local serving. Direct file:// opening is not supported because fetch may be blocked. Keep private notes private; do not enable public hosting without permission.

## Simplicity
Plain HTML/CSS/JS, no external dependencies, build system, database, or accounts. Do not redesign for routine additions. Ask only when necessary.

Typical prompt: Read AGENTS.md in my Notes repository and add this discussion to the index.

# AGENTS.md — Notes repository

## Purpose
This repository is a lightweight personal knowledge library. Turn user-approved discussions into readable, durable notes, with an alphabetical landing page. Simplicity is the primary design constraint.

## Start here
Read this file, the current index.html, and any relevant existing Markdown and HTML notes before making changes. Inspect the current branch and file versions; do not rely on previous chat context or hard-coded counts. A request to add a topic or discussion to the index authorizes the corresponding note and index updates. Ordinary questions or brainstorming alone do not authorize repository edits.

## File structure
- index.html: landing page with two switchable alphabetical views.
- topic-slug.md: editable source of truth for a discussion.
- topic-slug.html: standalone browser-readable counterpart, kept in sync with Markdown.
- AGENTS.md: repository workflow instructions, not an indexed knowledge topic.

Use lowercase, hyphen-separated filenames. Keep related concepts together in coherent documents rather than creating one file per term. Extend an existing document when the new material naturally belongs there; create a new document when it represents a distinct discussion. Preserve existing content unless the user requests revisions.

## Note format
Use a descriptive title, concise introduction, internal table of contents, clear headings, readable paragraphs, tables or lists where useful, and related-document links where relevant. HTML must be standalone, responsive, and readable offline, with simple CSS and a link back to index.html. Use unique, stable heading IDs; preserve existing IDs when editing. Markdown and HTML should convey equivalent content. Escape HTML text and attributes appropriately.

Distinguish documented evidence, interpretation, hypotheses, illustrative examples and open research questions. Do not invent citations or present speculative concepts as established findings. Preserve source links and caveats where available. If no independent verification was performed, say so.

## Landing page contract
Maintain both existing views:
1. Subjects: alphabetical entries for individual concepts, including useful aliases where they improve discoverability. Each links directly to the most relevant HTML heading using filename.html#heading-id.
2. Document titles: one entry per complete HTML note, sorted alphabetically by title.

Within each view, group by initial letter and sort entries alphabetically (case-insensitive). Show only letters with entries. Avoid exact duplicate entries; related terms may link to the same section. Use existing entries and destinations rather than duplicating content. Do not index AGENTS.md or other infrastructure files.

Preserve the existing DOM and JavaScript contracts:
- subject-view and document-view sections; subject-button and document-button controls.
- Each section contains a nav followed by h2 letter headings and immediately adjacent ul lists of li elements containing links.
- Subject letter IDs use A, B, etc.; document letter IDs use doc-A, doc-B, etc. Navigation hrefs match these IDs.
- Keep the view toggle, aria-pressed states and localStorage key notes-index-view.
- Keep the Favorites only checkbox (favorite-filter), favorite-status, and favorite-toggle behavior. Unselected entries display ☆; selected entries display a literal asterisk (*). Clicking toggles membership. Filtering hides non-favorites and empty letter groups/navigation links.
- Favorites are stored in localStorage under notes-favorites, as an array of strings keyed by section.id + "|" + link.getAttribute("href") + "|" + link.textContent. Preserve existing titles, hrefs and section IDs where practical so saved favorites survive. If a rename is necessary, consider a backward-compatible migration and disclose any impact.
- Favorites are independent between the two views, browser-local, and not synchronized. Do not commit personal favorites into the repository.

## Standard workflow
1. Read the current repository files and identify whether to extend a note or create one.
2. Convert the approved discussion into a structured Markdown note, retaining meaningful context and caveats.
3. Create or update its HTML counterpart with matching content and stable anchors.
4. Add or update relevant subject entries and the document-title entry in index.html. Preserve unrelated entries, alphabetical grouping, both views, favorites and storage compatibility.
5. Validate: check every new/changed href against its actual file and heading ID; check duplicate IDs, duplicate entries, sorting, letter navigation, Markdown/HTML parity and JavaScript syntax if changed. Test toggling, favoriting, filtering, reload persistence and mobile/offline behavior in a browser when available. Do not claim tests that were not performed.
6. Commit the changes using current file SHAs or equivalent conflict-safe operations. Prefer one coherent commit if supported; otherwise create destination notes before updating the index. Do not overwrite concurrent changes.
7. Report what changed, actual counts, links, commit status, decisions and any outstanding validation or blockers. If repository access is unavailable, say so rather than claiming edits.

## Design constraints
No frameworks, build system, database, external dependencies, authentication, decorative dashboards or unnecessary features unless explicitly requested. Keep the existing plain HTML/CSS/vanilla JavaScript approach. Do not redesign the index merely to add content. Ask only when an ambiguity materially affects the outcome.

## Typical new-thread request
"Read AGENTS.md in my Notes repository and add this discussion to the index."

These instructions apply to work in this repository; they do not override user instructions or platform safety requirements.

# phase20 round319 retained candidates (not admitted to ABox)

Source: official changelog 2.1.333 (latest; no 2.1.334, dated 2026-11-30), Mods reference
`/docs/en/plugins/mods/reference`, Mods create `/docs/en/plugins/mods/create`, docs overview index.

## Baseline (disk, HEAD before this phase)
- Instances 5518, relations 11255, boundaries 9, derived 583.
- TBox unchanged: 32 classes, 14 relation signatures, 14 standard terms, 6 alignments, 11 validation rules.
- Validator errors 0 / duplicates 0 / warnings 698; Reasoner errors 0 / duplicates 0 / derived 583 / warnings 10723 (historical domain/range and source-annotation warnings, non-blocking).

## Held: method/option/field refinements on existing namespace, event or render-site nodes
Public Mods reference still documents these as fields/options of an existing parent namespace or event;
no standalone method or render component leaf is closed, so no parallel instance was created:

- `$.prompt.submit`: consent flag, `wait:false`; `next.origin.isByPerson`.
- `$.state.set`: `lasts: "transcript"` persistence scope; read-only engine `$.state` values (permission mode/rules, MCP servers, terminal focus; loaded plugins).
- `$.session.append`: named row name/data fields; named row may carry no content.
- `$.process`: terminal and sandbox options refine existing process namespace.
- `$.http.fetch`: base64 request body, `timeoutMs` (≤10 min), `redirect: "manual"` refine fetch namespace; `$.http.stream` already admitted.
- `$.fs`: remove/rename/copy and byte-level writes; `$.fs.read`, `$.fs.readpath`; compare-and-set already admitted.
- `$.tool.register`: tool traits (read-only, concurrency-safe, destructive, runs code, search hint, when-to-use line, display title) refine existing registration node.
- `$.tool.run`: `content` / `isEnd` answer fields refine existing tool.run node.
- `$.model.complete`: schema/thinking request options; answering-model name in result.
- `$.session.usage()` / `session.measure`: promptCache warm/expiry/miss-reason fields refine existing usage node.
- `$.session.redact`, `$.clock.sleep`, `$.store.get`, `$.ui.place`, `$.ui.toast` options: subcalls of existing session/clock/store/ui parent nodes.
- Streaming calling convention: `async function*` generator; second parameter `{ signal }`; `next.origin` pluginId/isOfficial/agentId/tool_use_id fields refine existing origin node.

## Product / UI refinements
- `claude plugin validate` Runs list for commands/servers named by plugin or marketplace files; registered-name marking in `--json`.
- `/plugin` Built-in tab listing built-in plugins by group with plain names and org lock state; "Used by" row listing mods calling a provided noun.
- VS Code: fallback-model note; diff/permission prompt file-unavailable note; MCP input panel notice; Deny / Deliver / Always deliver held-message buttons; gateway sign-in link on rejected session error.
- REVIEW.md `/code-review` default-branch support already carried by existing `mem_review_md` / `review_md_*` rule nodes.

## Docs index landing pages (no standalone node)
`agent-sdk/overview`, `claude-ship`, `desktop-quickstart`, `desktop-scheduled-tasks`, `overview.md`,
`platforms`, `quickstart`, `terminal-guide` are navigation/landing pages; their discrete concepts are
carried by existing aggregate capability/product/session nodes.

## Excluded by red line
CSS theme tokens, navigation titles, prose, placeholders, secret/token constants, unreleased codenames,
community reverse-engineering material.

## Artifacts
Build `build_claude_code_ontology.py`; formal `generate_formal_ontology.py`; wiki boundaries
`refresh_wiki_boundaries.py`; query snapshot `export_query_ontology.py`; wiki `mkdocs build -d ../wiki-site`.

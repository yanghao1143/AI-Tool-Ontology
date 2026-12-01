# phase15 round318 retained candidates (not admitted to ABox)

Changelog 2.1.333 bullets judged as method/option/field refinements on existing
namespace, event or render-site nodes; evidence not closed on a discrete public
reference leaf, so no parallel instance was created.

## Mod API refinements (attach to existing namespace/event nodes)
- `$.prompt.submit`: consent flag and wait:false; `next.origin.isByPerson`.
- `$.state.set`: `lasts: "transcript"` persistence scope.
- `$.session.append`: named row may carry no content; name/data fields refine existing append node.
- `$.process`: terminal and sandbox options refine existing process namespace node.
- `$.http.fetch`: base64 body, timeoutMs (≤10 min), redirect manual refine fetch namespace.
- `$.fs`: remove/rename/copy and byte-level write operations; ifVersion CAS already admitted.
- `$.tool.register`: tool traits refine existing tool registration node.
- `$.tool.run`: content/isEnd fields in the answer refine existing tool.run node.
- `$.model.complete`: schema/thinking request options; answering-model name in result.
- `$.session.usage()` / session.measure: promptCache fields refine existing usage node.
- `$.session.messages({name})`: named-row read refines existing messages node.
- `$.ui.toast`: place/key/priority options refine existing toast surface node.
- `$.ui.open`: wait option resolves when pane closes; value passed to close.
- Streaming calling convention: async function* generator; second parameter `{ signal }`.
- `next.origin`: pluginId, isOfficial, agentId, tool_use_id fields refine existing origin node.
- Registered plugin names exposed by `claude plugin validate --json`; Runs list in validate output.

## Product / UI refinements
- `/plugin` Built-in tab listing built-in plugins by group; "Used by" row for a noun.
- VS Code: fallback model note, diff/permission prompt file-unavailable note, MCP input panel notice,
  Deny / Deliver / Always deliver held-message buttons, gateway sign-in link on rejected session error.
- `claude plugin validate --json` registered-name marking; command answer names only the writing plugin.

## Governance
- Refinements stay under the existing parent node's summary/attributes; candidates revisit only
  when the public Mods API reference closes a standalone method or render component.
- Community reverse-engineering and leaked sources remain excluded under B08 red line.

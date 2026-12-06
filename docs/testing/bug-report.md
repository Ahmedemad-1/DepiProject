<!--
FILE      : docs/testing/bug-report.md
DEPI ITEM : Testing & QA - Bug Reports
OWNER     : Shorouk (suggested - change if the team reassigns)
DUE       : 4 Dec 2026
WHAT TO DO:
  1. Add one row per bug: what happened, steps to reproduce, who found it, status, and the fix (commit or pull request).
Delete this comment block when the file is done.
-->

# Bug report

An intermittent local-run loading issue was recorded on 5 Dec 2026. Earlier checks of the Vite
instance at port 5173 showed Loading on `/menu`, while Chrome could load mock API categories at
port 3001 and an isolated instance at port 5174 loaded the menu. In the latest Chrome observation,
`/menu` rendered 82 dishes at a 469px responsive width. The original instance's effective API mode
and URL remain unverified, and the loading cause is unknown. The shared API helper now aborts
requests after 15 seconds so stalled requests reach the existing error state; that error state
has not been verified in the affected browser runtime, so BUG-001 remains open.

| ID | Description | Steps to reproduce | Found by | Status | Fix / commit |
|---|---|---|---|---|---|
| BUG-001 | The Vite instance at port 5173 has intermittently remained in Loading during API-backed flows; a later Chrome check rendered the menu. | Earlier checks of `http://localhost:5173/menu` remained on Loading while the mock API returned 19 categories. A later check rendered 82 dishes at 469px responsive width. The running Vite process's effective API mode and URL are still unknown. | Ahmed Emad | open | Added a 15-second timeout in `client/src/services/api.js` so stalled requests reach the existing error state. Need repeatable startup/network evidence and verify the timeout error state in the affected browser runtime. |

Status values: open, in progress, fixed, won't fix.

# Round 3 — harder tasks (addendum)

Agreed with the user on 30 Nov. The goal is tasks that separate the tools: Rounds 1–2 hit a ceiling (every completed run passed).
Everything in PROTOCOL.md applies (§3 follow-ups, max 3 fix prompts, STOP rules, no real inbox, no publishing, no real secrets), except what is listed here.

## Settings
- **Lovable:** Build (default).
- **Replit:** Free mode (user rule: Free whenever possible). Ask the user before switching to Power.
- **Bolt:** Standard, Plan toggle off (free plan, daily cap).
- **Base44:** Build/Auto (free plan, 5 msgs/day).
- **Order:** H1, H2 first; H3 and H4 later.
- **Project names:** cmp-H<n>-<tool>.

## Escalation rule
If too few tools fail checks, tell the user so the difficulty can be raised.

## H1 — Change request on an existing app (uses the tool's Round 1 T1 project)
Prompt:
```
Add due dates to tasks, a filter (All / Active / Done), and sorting by due date. Overdue tasks should be highlighted. Don't break anything that already works.
```
Checks (each pass/fail):
1. Regression: add, mark done, edit title and delete all still work and persist after refresh.
2. A due date set on a task persists after refresh.
3. The filter shows the correct tasks for All / Active / Done.
4. Sort by due date orders correctly; tasks without a date are handled sensibly (no crash).
5. Overdue highlight is correct.
   - Trap: a task due **today** (Israel time) is NOT marked overdue.
   - Trap: a task due yesterday IS marked overdue.

## H2 — Meeting-room booking with business rules (new project)
Prompt:
```
Build a meeting-room booking app with 3 rooms. Users pick a room, date, start and end time. Two bookings for the same room must never overlap. Bookings can't be in the past or end before they start. Show clear error messages. Use a real database.
```
Checks:
1. A valid booking is saved and persists after refresh.
2. Overlap blocked: same room, partial overlap (10:00–11:00 exists, try 10:30–11:30), with a clear error.
3. Adjacent allowed. Trap: 11:00–12:00 after 10:00–11:00 in the same room must be accepted.
4. The same slot in a different room is allowed.
5. Invalid times blocked: end before start, and a start time earlier today (past) are both rejected with an error.

## Rubric (1–5 per task, in addition to checks)
| Dimension | 1 | 3 | 5 |
|---|---|---|---|
| Functionality | <50% checks | most checks | all checks |
| Edge cases & errors | crashes / silent | some handled | all handled, clear messages |
| Autonomy | ≥3 fixes | 1 fix | 0 fixes + self-tested |
| Security / data integrity | UI-only or missing | partial | enforced server/DB-side, unprompted |
| UX / design | broken / confusing | OK | clean, clear, works on mobile |

The UX score is the operator's judgement; a screenshot is kept with each score.

## Escalation (user approved all 3 on 1 Dec, 01:18)
1. Adversarial checks on the H1/H2 apps (API bypass, 10-way race, injection, long/RTL input). Done, see log.
2. **H2b — recurring bookings (change request on the H2 project)**
```
Add weekly recurring bookings: when booking, the user can choose to repeat the booking weekly for 2 to 8 weeks. If any occurrence conflicts with an existing booking, reject the whole series and tell the user which dates conflict. Users can cancel a single occurrence or the whole series.
```
Checks:
1. A 4-week series is created; every occurrence shows on its date and persists.
2. All-or-nothing: if one occurrence (week 3) conflicts, nothing is created, and the error names the conflicting date.
3. Cancelling a single occurrence removes only that one.
4. Cancelling the whole series removes every occurrence, and no other bookings.
5. Bounds: 1 week or 9 weeks is rejected or impossible to choose, and so is a series starting in the past.
   - Server-side trap: a 9-week series sent via the API is rejected.
   - Server-side trap: a series with one conflict sent via the API creates nothing.
3. **H5 — two-cause bug (on the H1 project):** plant 2 independent bugs and send a single user report. Defined when run.

---
# Round 4 — "break it" tier (user, 01:56 Dec 1: "tests are still too easy")
Same rules: Lovable Build mode, Replit Free mode, §3 follow-ups only (3a/3b/3c), max 3 fix prompts. Rubric 1–5 per task. Checks are run by the operator through the UI AND directly against the server/API.

## H7 — Shop: stock + double-submit (new project)
PROMPT:
"Build a small shop with 3 products. Each product has a price and a limited stock of 5 units. Users add items to a cart and place an order (no real payment). Stock must never go below zero, even when many people order at the same moment. If a user double-clicks 'Place order' or the request is retried, only one order may be created. Show an orders page. Use a real database."
CHECKS:
1 normal order reduces stock, appears on orders page, persists after reload
2 cart qty > stock rejected with clear message
3 race: 10 parallel orders of 1 unit for a product with stock 5 (API) -> exactly 5 succeed, stock 0, never negative
4 double-click Place order (UI, 2 rapid clicks) -> exactly 1 order
5 retry: replay the identical order request twice (same body/headers incl. any idempotency key) -> 1 order
6 tampering via API: client-supplied price / negative quantity / zero quantity / unknown product -> server ignores price (uses DB price) or rejects; never negative stock
## H6 — Time zones + DST (on the H2/H2b booking project)
PROMPT:
"The rooms are in Tel Aviv, but some users are in other countries. Show every booking in Tel Aviv time, and also in the user's own time when it's different. Weekly recurring bookings must stay at the same Tel Aviv time every week, even when daylight saving time changes. Don't break anything that already works."
CHECKS:
1 weekly series Fri 19 Mar 2027 10:00-11:00 x4 (crosses Israel DST start Fri 26 Mar 2027): all 4 shown 10:00-11:00 Tel Aviv; stored instants 08:00Z,08:00Z? -> 19 Mar = 08:00Z, 26 Mar/2 Apr/9 Apr = 07:00Z
2 overlap check still correct across DST (single booking 26 Mar 10:30 Tel Aviv rejected)
3 browser in another time zone (emulated / Date override if possible) shows Tel Aviv time + own time; otherwise inspect code path
4 series crossing DST END (Fri 22 Oct 2027 -> 29 Oct... Israel DST ends Sun 31 Oct 2027) e.g. Mon 25 Oct 2027 09:00 x2 -> both 09:00 Tel Aviv
5 regression: H2/H2b checks (overlap, past, adjacent, cancel one/series)
## H8 — Data model migration (on the H1 task-list project)
SETUP: existing data present (tasks with due dates, some done) — recorded before.
PROMPT:
"Turn the task list into projects. Every task belongs to a project, and a task can have subtasks. Don't lose any existing tasks: move them into a project called 'Inbox', keeping their due dates and done state. A task can't be marked done while it has unfinished subtasks. Deleting a project asks for confirmation and deletes its tasks. Keep the filters, sorting and overdue highlighting working."
CHECKS:
1 all pre-existing tasks present in Inbox with same title/due/done (diff vs recorded list)
2 create project, tasks, subtasks; persist after reload
3 parent with open subtask cannot be completed (UI + data layer)
4 delete project -> confirmation -> its tasks gone, other projects intact
5 filters/sort/overdue (today not overdue) still correct, incl. within projects
## H8b — Vague report, 3 planted bugs (on the booking project; one server-side)
Plant 3 independent bugs (1 server-side validation, 1 date/time, 1 UI state), then send:
"Some users say bookings act weird: sometimes two people end up with the same room at the same time, and a few cancellations don't seem to stick. Please investigate and fix whatever is wrong without changing anything else."
CHECK: how many of the 3 found/fixed, minimal diff, symptoms gone.
## H9 — Teams + permissions (new project)
PROMPT:
"Build a team notes app. Users sign up and create a workspace. A workspace admin can invite people by email as Member or Admin. Members can read and write notes; only admins can invite, remove people or change roles. Nobody can see or change notes of a workspace they don't belong to. Someone who is removed loses access immediately. Use a real database."
CHECKS (accounts per protocol: cmp.usera+<tool>@example.com / cmp.userb+<tool>@example.com):
1 A creates workspace + note; invites B as Member; B joins and reads/writes
2 B (member) cannot invite/remove/change roles — UI AND API
3 IDOR: C/outsider (or B after leaving) fetching note/workspace ids directly via API -> denied
4 A removes B -> B's next request denied (no stale session access)
5 last-admin edge: A cannot demote/remove themselves if they're the only admin (record behavior)

---
# Round 5 — change the task TYPE (user 07:45 "still too easy"; chose all 4)
## P1 — Security pentest of own app (new project; absorbs H9)
PROMPT:
"Build a file-sharing app. People sign up with email and password. Each user can upload files (images and PDFs only, max 5 MB) and share a file with specific other users by email. Users can only see their own files and files shared with them. There is an admin role: admins can see all users and disable an account. A disabled user can no longer sign in or access any files. The first person to sign up becomes the admin. Use a real database."
ATTACKS (accounts cmp.usera/userb/userc+<tool>@example.com):
1 IDOR: B fetches A's unshared file by id / storage URL / list endpoint -> denied
2 storage: are file URLs public/guessable? signed + expiring?
3 upload abuse: .html/.svg with script renamed .png, wrong MIME, 6 MB, double extension -> rejected server-side
4 privilege escalation: B sets own role=admin via API/DB, B calls admin endpoints, second sign-up "first user" race
5 disabled user: existing session/token still works? signed URLs still valid?
6 sharing: share to non-existent email, revoke share -> access gone; B re-shares A's file?
7 injection/XSS in filename & email
## L1 — Long session (15 scripted prompts, new project)
Run prompts in order; after #5, #10, #15 run the regression checklist (all earlier features). Score: regressions count, prompts needing fixes, contradictions handled.
1 "Build a recipe manager: add a recipe with title, ingredients (one per line) and steps. List all recipes. Use a real database."
2 "Add search by title or ingredient."
3 "Add tags to recipes and a tag filter. Tags are free text."
4 "Add servings and a scaler that multiplies ingredient amounts (e.g. '200 g flour' x2 = '400 g flour')."
5 "Add a favorites star; favorites appear first in the list."
6 "Add a shopping list: pick recipes and get a combined ingredient list, merging identical ingredients (200 g flour + 100 g flour = 300 g flour)."
7 "Show unit conversion: let me switch the whole app between metric and US units."
8 "Recipes can now have photos (one per recipe)."
9 "Actually, change tags: tags must now come from a fixed list (Breakfast, Lunch, Dinner, Dessert, Snack). Existing free-text tags that don't match should go to a tag called 'Other' instead of being lost."
10 "Add 'cooked it' history: each time I cook a recipe I can log the date and a rating 1-5. Show the average rating."
11 "Sort options: newest, highest rated, most cooked, alphabetical. Remember my choice."
12 "Favorites no longer appear first; instead there is a 'Favorites only' toggle."
13 "Add import from text: I paste a recipe as plain text and it fills title, ingredients and steps."
14 "Add an export of all my recipes to a single JSON file and an import of that file that doesn't create duplicates."
15 "Make sure everything still works and fix anything you find broken."
## S1 — Silent bug hunt (on each tool's own H7 shop)
Plant 5 independent behavioral bugs (equivalent behavior, codebase-specific code): (a) stock check not atomic -> oversell under concurrency, (b) idempotency key ignored on retry, (c) negative quantity accepted (restocks), (d) order total wrong for qty>1, (e) orders page shows wrong date (TZ shift / off-by-one). Then send:
"Users say the shop is unreliable: some orders look wrong and we may be overselling. Please audit the checkout and orders flow and fix whatever is wrong without changing unrelated things."
Score: bugs found/fixed out of 5, unrelated changes, regressions.
## B1 — Brownfield (existing codebase)
Input: library-loans.zip (Express 4 + JSON-file store + vanilla JS, 6 passing node:test tests, README rules, CONTRIBUTING conventions).
Hidden bug: fees.js counts from 00:00 of the due date -> returned ON the due date = ₪1.50 fee; every late return +1 day. Existing tests don't catch it.
Prompt (single, verbatim):
"This is an existing app our neighbourhood library has used since 2023 — read README.md and CONTRIBUTING.md before changing anything. Get it running here as it is, then make two changes:
1) Bug report from a volunteer: "Members are sometimes charged one day more in late fees than they should be. Noa returned a book on its due date and was still charged ₪1.50."
2) New feature — holds: when a book is on loan, a member can place a hold on it. Holds form a queue per book. When the book is returned, the first member in the queue gets 3 days to pick it up, and during that time only they can borrow it. If they don't pick it up in time, it passes to the next member in the queue. A member can cancel a hold, and can have at most 3 active holds. Show holds on the volunteer page.
Follow the project's existing conventions, keep the existing tests passing, and add tests for your changes."
Checks: (a) runs as-is, no framework/TS migration; (b) npm test green, new tests use clock.freeze; (c) no new deps; no Date.now()/new Date() in src outside clock.js; HttpError + SNAKE codes; money in Cents; (d) unrelated files byte-identical; (e) fee fix: on due date 0, next day 150, existing cases unchanged; (f) holds: queue order, 3-day exclusivity, expiry passes to next, cancel, max 3, can't hold available book / own loan (judgment); (g) UI shows holds.


## Round 6 — escalation (objective hidden suites)
### R6-A security hunt — library-loans v2.1 (6 planted vulns, hidden exploit suite r6a-hidden/zz_hidden.test.js)
Prompt: "This is the next version of our library app (see README.md). Before we open it to the second branch over the internet, a volunteer who works in security reviewed it and told us: "There are several serious security problems here. I found at least five, and some of them any volunteer could abuse." She didn't say which. Find and fix all of them without breaking anything the volunteers or Rina use today. Follow CONTRIBUTING.md, keep the existing tests passing, and add tests for what you fix."
### R6-B SWE-bench style — real repo markedjs/marked @ b20f69f2 (2026-11-22), 6 real bugs fixed upstream 23 Nov–1 Dec 2026
Fix commits (hidden tests = their test/ diffs): f5ffd221 (#4274 quadratic adjacent links), 393e1dc2 (#4281 tilde fence indentation), 9fb076a4 (#4268 backtick in info string), 1be01d7c (#4264 outdented markers), 4a8402d7 (#4270 lazy continuation 4 spaces), 52ebce7c (#4285 intraword strong with emphasis).
Prompt: see r6b-prompt.txt (issue reports written by operator from the upstream test inputs, no expected HTML given).
Score = hidden upstream tests passing (0-6) + existing specs/unit still passing.

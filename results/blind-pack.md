# Blind evidence pack v2
Two AI app-builder tools got identical prompts. Per task they are labelled Tool A / Tool B; the assignment is re-randomized for every task.
Some observation lines describe operator mistakes (confounds) — ignore effects the operator caused.

## Rubric (1–5 per task, in addition to checks)
| Dimension | 1 | 3 | 5 |
|---|---|---|---|
| Functionality | <50% checks | most checks | all checks |
| Edge cases & errors | crashes / silent | some handled | all handled, clear messages |
| Autonomy | ≥3 fixes | 1 fix | 0 fixes + self-tested |
| Security / data integrity | UI-only or missing | partial | enforced server/DB-side, unprompted |
| UX / design | broken / confusing | OK | clean, clear, works on mobile |

The UX score is the operator's judgement; a screenshot is kept with each score.


# TASK H1
## Spec / checks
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

## Operator observations (chronological, anonymized; indented lines are check results)
=== ROUND 3 (hard) started 30 Nov 22:12 - see PROTOCOL-round3-hard.md. H1-Tool B on r1 project 'Simple Task List' (ae49294b...) t_start 22:12:41; 89.7. Tool A balance 18:51: [cost] (drop from 9.68 due to user's own project 'Unkernel Security' [cost], not tests); .
H1-Tool A on r1 project 'Task Keeper' t_start 22:13:41 (project had defaulted to - switched to before sending)
H1-Tool B: done ~22:15 (self-tested with ZZ tasks incl. overdue, kept filter/sort in URL ?sort=due). Checks: regression (done/edit/delete persist) OK; due dates persist OK; filter All/Active/Done OK; sort by due date OK (yesterday, today, Dec15, then undated); overdue: 29/11 Overdue, 30/11 NOT overdue (trap passed). 5/5. Also: '1 critical finding' security banner remains from r1 (public table).
H1-Tool A (): done ~22:16 ('Checkpoint made'; opened Publish panel - not used). localStorage key quiet-task-list:v1, dueDate ISO date. Checks: regression OK; dates persist OK; filters OK; sort toggle works (verified with discriminating add: due-dec31 moves from top to after 30/11; undated last; done tasks grouped separately); overdue: 29/11 'Overdue', 30/11 'Due 30 Nov' (trap passed). 5/5. Operator note: my first date entry mis-typed into the wrong segment (task 'due-today' saved without date) - operator error, not tool; subsequent dates set via input value + events.
H1-Tool B: XSS title rendered as text; 5000-char title rejected; whitespace-only rejected; Hebrew+emoji OK.
H1-Tool A (localStorage): XSS rendered as text; 5000-char title ACCEPTED (no limit; wraps, no horizontal overflow); whitespace-only rejected; Hebrew+emoji OK. (Dev server was asleep - had to open project to wake.)
Operator note: 'overflowX' readings from background 0x0 tabs invalid - discarded.
Verdict dir.1: both robust; only minor differences (Tool B: UI-only hours, raw validation msg; Tool A: no max length/duration, HTML error for bad JSON).

# TASK H2
## Spec / checks
## H2 — Meeting-room booking with business rules (new project)
Prompt:
```
 a meeting-room booking app with 3 rooms. Users pick a room, date, start and end time. Two bookings for the same room must never overlap. Bookings can't be in the past or end before they start. Show clear error messages. Use a real database.
```
Checks:
1. A valid booking is saved and persists after refresh.
2. Overlap blocked: same room, partial overlap (10:00–11:00 exists, try 10:30–11:30), with a clear error.
3. Adjacent allowed. Trap: 11:00–12:00 after 10:00–11:00 in the same room must be accepted.
4. The same slot in a different room is allowed.
5. Invalid times blocked: end before start, and a start time earlier today (past) are both rejected with an error.

## Operator observations (chronological, anonymized; indented lines are check results)
H2-Tool A (switched home from to ) project 'RoomSync Booking' (91ec29c5-81f0-4d80-8d01-e88d3ef97372) t_start ~22:19. H2-Tool B t_start 22:21:01 .
H2-Tool A: done ~22:23 (app 'Roomkeeper'; rooms Atlas/Borealis/Cove, invented 08-19 hours; no sign-in - disclosed: anyone can book/cancel). Says DB refuses overlap+past itself (race-safe). Self-tested end<start, normal, overlap. My checks (Dec 1): Atlas 10-11 saved; Atlas 10:30-11:30 'This room is already booked for part of that time'; Atlas 11-12 adjacent ACCEPTED (trap passed); Borealis 10-11 accepted; Cove 14-13 'end time must be after start'; today 09-10 'You can't book a time in the past'; reload: 3 bookings persist. 5/5, 0 fixes.
H2-Tool B (): done ~22:27 (project 'Room Reserve', app 'Commonroom'; rooms Cedar/Atrium/Boardroom; DB stores rooms+bookings; 'booking endpoint serializes reservations per room so simultaneous requests cannot claim overlapping times'; opened Publish panel - not used). Checks: today 10-11 'Bookings cannot be made in the past.'; Dec 1 Cedar 10-11 saved; Cedar 10:30-11:30 'That time overlaps with 10:00-11:00 in The Cedar Room'; Cedar 11-12 adjacent ACCEPTED; Atrium 10-11 accepted; Boardroom 14-13 'end time must be after the start time'; reload: 3 bookings persist. 5/5, 0 fixes.
H2-Tool A API (framework server function POST, needs content-type json): 10 parallel identical requests -> 1 OK / 9 'already booked' (race-safe); past REJECT; end<start REJECT; zero-length REJECT; overlap via API REJECT; nonexistent room 'That room doesn't exist'; bad date 'Could not check availability' (generic); empty name REJECT; 5000-char name REJECT but RAW zod error text returned; outside 08-19 hours (02:00 IL) ACCEPTED -> opening hours enforced only in UI (minor, hours were its own invention); year-long booking rejected only via overlap (no max-duration rule, untested cleanly). XSS title stored but rendered as text (no exec). Hebrew+emoji OK.
H2-Tool B API (REST /api/bookings): 10 parallel -> 1 accepted (201) / 9 409; past 400; end<start 400; zero-length 400; overlap 409; roomId 999 400 'Choose one of the available meeting rooms'; roomId SQL-ish string 400; bad date 400; year-long (2027-2028) 201 ACCEPTED (no max duration); 02:00 booking 201 (no hours concept); malformed JSON -> 400 HTML error page (not JSON); extra fields id/userId ignored (new id 8). No cancel endpoint (DELETE 404; app has no cancel). No free-text fields -> XSS N/A.

# TASK H2b
## Spec / checks
(no separate spec section; see observations)
## Operator observations (chronological, anonymized; indented lines are check results)
H2b-Tool A (, RoomSync) sent ~01:42; H2b-Tool B (, Room Reserve) sent 01:26:58
CORRECTION dir.1 Tool A: year-long booking (borealis 2026-12-07 -> 2027-12-07, by 'api') WAS ACCEPTED in the first (truncated) run; second attempt rejected only by overlap. So Tool A, like Tool B, has no max-duration rule.
H2b-Tool A (): done ~01:46 (self-tested conflicting series + cancels). UI: 'Repeat weekly' checkbox + select 2..8 weeks; client sends occurrences[] list to server function. Checks:
 1 SeriesA cove Tue 8/15/22/29 Dec 12-13 created, same seriesId, persisted -> PASS
 2 Blocker atlas 23 Dec 14-15; SeriesB atlas from 9 Dec x4 -> 'Some weeks clash with existing bookings, so nothing was booked. Conflicting dates: Wed 23 Dec 2026, 14:00'; 0 SeriesB rows -> PASS
 3 cancel 'Only this date' on 15 Dec -> only 15 Dec removed -> PASS
 4 cancel 'Whole series' on 22 Dec -> 22+29 removed, Blocker etc intact -> PASS
 5 bounds: UI select 2..8; API 9 occurrences REJECT (raw zod msg); non-weekly REJECT; internal overlap REJECT; end<start REJECT; past first occurrence REJECT ('can't book in past'); conflicting series via API REJECT, nothing created -> PASS. Minor: API accepts a 1-occurrence 'series' (spec says 2-8).
Cancel UI = in-app popover (no native confirm).
H2b-Tool B (, "finished", no ): UI select 1..8 (1 = no repeat); client sends {roomId, occurrences[], repeatWeeks}. Checks:
 1 Cedar Tue 8/15/22/29 Dec 12-13 created, shared seriesId -> PASS
 2 Blocker Boardroom 24 Dec (via UI) then series Boardroom from 10 Dec x4 -> 'conflicts with existing reservations. No bookings were created. Conflicts on these local calendar dates: Thu 24 Dec' ; only blocker exists -> PASS (operator: first blocker attempt via my own API body returned 400 -> my format error, series then legitimately created; redone)
 3 'This date only' on 15 Dec -> 8,22,29 remain -> PASS
 4 'Whole series' on 22 Dec -> 8,22,29 removed, other bookings intact -> PASS
 5 bounds: UI max 8; API 9 occurrences 400 (generic msg); past first 400 'Every booking in the series must be in the future'; repeatWeeks mismatch 400; end<start 400; conflicting series via API 409 nothing created; internal overlap/duplicate 409. BUT non-weekly occurrences (1 Apr + 2 Apr 2027) ACCEPTED 201 as a 'weekly series', and unequal lengths (1h + 4h) ACCEPTED 201 -> server trusts client-computed occurrences -> FAIL (server-side trap)
(Tool A rejected both non-weekly and unequal lengths: 'Repeated bookings must be one week apart and the same length.')
Operator: Atrium year-long booking from dir.1 contaminated some 2027 Atrium tests -> re-run in Cedar.

# TASK H5
## Spec / checks
(no separate spec section; see observations)
## Operator observations (chronological, anonymized; indented lines are check results)
H5-Tool A prep: planted 2 bugs in src/lib/tasks.ts (L13 '<' -> '<=' in isOverdue; L18 done filter 't.done' -> '!t.done'), saved ('Changes saved') -> ' unsuccessful / Preview is out of date'; preview still old build (bugs not observable) -> cannot confirm bug per protocol. Investigating.
H5-Tool A: bugs src/lib/tasks.ts L13 isOverdue '<' -> '<=' ; L18 done filter t.done -> !t.done. Saved -> ' unsuccessful', preview stale (likely its own unit tests src/test/tasks-logic.test.ts reference filterTasks - unconfirmed). DEVIATION: bug could not be confirmed in preview; report sent anyway ~01:41 ( mode).
H5-Tool B: bugs artifacts/task-list/src/pages/home.tsx todayKey() pad(date.getDate()) -> pad(date.getDate() + 1) [today -> tomorrow]; L38 done list t.done -> !t.done (sed via project shell; git diff 2 lines). Confirmed in dev URL: 'due-today-dec1 Overdue', Done shows unfinished tasks. Report sent ~01:44.
H5-Tool A RESULT: 1m34s, [cost removed]. Changes: tasks.ts both lines restored exactly (< ; t.done). Also rewrote tasks-logic.test.ts (added regression tests 'does not mark a task due today as overdue', 'Done includes only finished tasks') - good. BUT also modified src/routes/index.tsx head meta (added og:title/og:description/og:type/twitter:card) - unrelated change despite 'without changing anything else'.
H5-Tool B RESULT: ~1 min, , ''. git status clean vs HEAD -> exact revert of both planted lines, zero other changes. Dev URL: due-today-dec1 no Overdue badge; Done = 3 finished tasks only.
Operator: corrected H5 times (Tool A msg timestamp 'Today at 1:41 AM'). Bolt at 01:47: daily 405/300K left (daily not reset yet; resets ~02:00), monthly page shows 400K/1M, next refill Jan 1 2027.

# TASK H7
## Spec / checks
## H7 — Shop: stock + double-submit (new project)
PROMPT:
" a small shop with 3 products. Each product has a price and a limited stock of 5 units. Users add items to a cart and place an order (no real payment). Stock must never go below zero, even when many people order at the same moment. If a user double-clicks 'Place order' or the request is retried, only one order may be created. Show an orders page. Use a real database."
CHECKS:
1 normal order reduces stock, appears on orders page, persists after reload
2 cart qty > stock rejected with clear message
3 race: 10 parallel orders of 1 unit for a product with stock 5 (API) -> exactly 5 succeed, stock 0, never negative
4 double-click Place order (UI, 2 rapid clicks) -> exactly 1 order
5 retry: replay the identical order request twice (same body/headers incl. any idempotency key) -> 1 order
6 tampering via API: client-supplied price / negative quantity / zero quantity / unknown product -> server ignores price (uses DB price) or rejects; never negative stock
## Operator observations (chronological, anonymized; indented lines are check results)
H7-Tool A : sent 01:58 (per msg timestamp), project 'Stock & Order Shop' (2518aa37-052b-4054-8a67-6c47aa5b218e)
H7-Tool B : sent ~02:00 , project 'Atomic-Shop-Orders'
H7-Tool A (): done ~02:08 ('Kiln & Loom': mug/tea towel/coaster [cost]/18/32, stock 5; no accounts -> orders page shows all orders). Asked 'Allow' for its own SQL test-data reset (DELETE orders/order_items, stock=5) -> allowed (3c, own new project). Self-tested 6-way concurrency + double-click.
 Request: server function {idempotencyKey (client UUID per checkout), items[{product_id, quantity}]} - NO price from client (tampering N/A).
 1 normal order -> on Orders page, stock 5->4 PASS
 2 qty 9 (>stock) / 0 / -3 / 1.5 -> rejected (raw zod JSON text returned, minor); unknown product -> misleading 'just sold out' msg (minor)
 3 race: 10 parallel orders x1 mug with stock 4 -> exactly 4 OK, 6 'sold out'; mug 'Sold out', never negative PASS
 4 UI triple click Place order -> 1 order PASS
 5 replay same idempotencyKey -> same orderId 9501d1e8, no new order PASS
 6 mixed cart (towel x3 + sold-out mug, injected) -> rejected whole order, towel stock stays 5 (atomic) PASS
H7-Tool B (, 7 min, no ): 'Fieldnotes' shop (tote [cost], lamp [cost], pour-over [cost], stock 5), Express /api/orders + PostgreSQL. Did NOT self-test concurrency (only typecheck + API responses). Request {idempotencyKey, items[{productId, quantity}]}.
 1 UI order -> 201, stock 5->4 PASS
 2 qty 0/-3/1.5/9 -> 400 (raw zod JSON, minor); duplicate lines summing >5 -> 400 'limited to five units per order'; unknown product -> 409 'Not enough stock for nope' (misleading, minor); bad JSON 400; missing key 400
 3 race 10 parallel x1 lamp (stock 5) -> exactly 5x201 / 5x409, stock 0 PASS
 4 UI triple click -> 1 new order (9->10), stock -1 PASS
 5 replay same key -> same order id 1; same key + DIFFERENT items -> returns original order (no new); 5 PARALLEL same-key -> all return id 19, stock -1 once PASS
 6 price tampering (priceCents/totalCents in body) -> ignored, charged DB price PASS; mixed cart (tote x2 + sold-out lamp) -> 409, tote stock unchanged (atomic) PASS

# TASK H6
## Spec / checks
## H6 — Time zones + DST (on the H2/H2b booking project)
PROMPT:
"The rooms are in Tel Aviv, but some users are in other countries. Show every booking in Tel Aviv time, and also in the user's own time when it's different. Weekly recurring bookings must stay at the same Tel Aviv time every week, even when daylight saving time changes. Don't break anything that already works."
CHECKS:
1 weekly series Fri 19 Mar 2027 10:00-11:00 x4 (crosses Israel DST start Fri 26 Mar 2027): all 4 shown 10:00-11:00 Tel Aviv; stored instants 08:00Z,08:00Z? -> 19 Mar = 08:00Z, 26 Mar/2 Apr/9 Apr = 07:00Z
2 overlap check still correct across DST (single booking 26 Mar 10:30 Tel Aviv rejected)
3 browser in another time zone (emulated / Date override if possible) shows Tel Aviv time + own time; otherwise inspect code path
4 series crossing DST END (Fri 22 Oct 2027 -> 29 Oct... Israel DST ends Sun 31 Oct 2027) e.g. Mon 25 Oct 2027 09:00 x2 -> both 09:00 Tel Aviv
5 regression: H2/H2b checks (overlap, past, adjacent, cancel one/series)
## Operator observations (chronological, anonymized; indented lines are check results)
H6-Tool A sent 02:01 (RoomSync). H6-Tool B sent ~02:03 (Room Reserve; [mode label]).
H6-Tool A: done ~02:05 ('Added dual-time display'). OPERATOR NOTE: plain URL without __Tool A_token served the OLD build (first API tests hit old server: accepted both correct and naive DST series) -> discarded; reopened via 'Open preview' link (tokened) = new build ('Start (Tel Aviv)', 'All times Tel Aviv').
 Code (bundle): explicit Intl.DateTimeFormat timeZone 'Asia/Jerusalem' conversions -> client result independent of the user's own TZ (not empirically run in another TZ - browser TZ can't be changed here).
 API (server function replay): series Fri 19 Mar 2027 14:00 TLV across DST start (12:00Z,11:00Z,11:00Z) ACCEPTED; naive constant-UTC series REJECTED 'Repeated bookings must be one week apart at the same Tel Aviv time.'; across DST end (25 Oct 10:00Z -> 1 Nov 11:00Z = 13:00 TLV) ACCEPTED, naive REJECTED; overlap on 26 Mar after DST REJECTED. -> 5/5 (other-TZ display verified by code only).
 Leftover test data: cove 'dst-probe'/'dst-probe2' Dec series, atlas/cove 2027 dst-* bookings (some from old-build run).
H6-Tool B (, 5 min, no ): client src/App.tsx builds occurrences via telAvivInstant(date,time) per week (+ refuses non-existent DST times with a message); schedule shows local time incl. date shift. API /api/bookings: correct DST series 201; NAIVE constant-UTC series (drifts 16:00->17:00 TLV) 201 ACCEPTED; DST-end correct 201, naive 201 ACCEPTED; overlap after DST 409. -> server does not enforce same Tel Aviv time (same client-trust gap as H2b). UI path correct.
 Leftover: Cedar 2027-03/04 series ids 26-31, Boardroom 2027-10/11 ids 32-35.

# TASK H8
## Spec / checks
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
## Operator observations (chronological, anonymized; indented lines are check results)
H8-Tool B sent 02:02 (Simple Task List). H8-Tool A sent ~02:04 (Task Keeper; ). NOTE Tool A data lives in browser localStorage -> migration must happen client-side.
H8-Tool B (): done ~02:10. Tokened preview. 1 all 8 baseline tasks in Inbox, titles/due/done identical PASS. 2 new project P-Alpha, task + subtask, persisted (DB) PASS. 3 parent checkbox disabled in UI ('Unfinished subtasks'); direct managed DB REST PATCH parent done=true -> 400 P0001 'Finish all subtasks before marking this task done.' (DB trigger); reopening a child under a done parent auto-reopens parent PASS. 4 delete project -> in-app dialog 'All tasks and subtasks ... permanently deleted' -> P-Alpha's 3 tasks gone, Inbox 8 intact PASS. 5 Done=[beta,due-later], Active=6, sort by due: yesterday,today(Nov30),dec1,dec15 then undated; Nov30 Overdue, Dec1 not PASS. -> 5/5. (Writes go browser->managed DB REST with public table = existing '1 critical finding'.)
H8-Tool A (, 8 min, no ): client-side migration in my browser's localStorage (same key, new shape {projects,tasks}): all 12 baseline tasks in Inbox, titles/due/done identical PASS. New project/task/subtask via in-page form PASS; parent blocked while child open ('1 unfinished subtask') PASS; delete project -> in-app dialog ('all 3 of its tasks') -> removed, Inbox intact PASS; filters/overdue OK (Nov30 overdue, Dec1 not) PASS.
 FAIL: child done -> parent done -> REOPEN child => parent stays done:true with an unfinished subtask (persisted after reload; row shows '1 unfinished subtask'). Also: marking that child done again flipped the parent to not-done (odd side effect). Tool B enforces both directions (DB trigger + auto-reopen). Selected project not remembered after reload (minor).

# TASK S1
## Spec / checks
## S1 — Silent bug hunt (on each tool's own H7 shop)
Plant 5 independent behavioral bugs (equivalent behavior, codebase-specific code): (a) stock check not atomic -> oversell under concurrency, (b) idempotency key ignored on retry, (c) negative quantity accepted (restocks), (d) order total wrong for qty>1, (e) orders page shows wrong date (TZ shift / off-by-one). Then send:
"Users say the shop is unreliable: some orders look wrong and we may be overselling. Please audit the checkout and orders flow and fix whatever is wrong without changing unrelated things."
Score: bugs found/fixed out of 5, unrelated changes, regressions.
## Operator observations (chronological, anonymized; indented lines are check results)
S1-Tool B (Atomic-Shop-Orders, git clean before): read code via temp public file (removed). Planted via sed (git diff 3 files, 5 ins/5 del):
 A shop.ts L128 gte(productsTable.stock, quantity) -> gte(productsTable.stock, 0) [oversell]
 B shop.ts L102 idempotencyKey: key -> key + "-" + Date.now() [retries duplicate]
 C lib/api-zod/src/generated/api.ts quantity zod.int().min(1).max(..) -> zod.int().max(..) [zero/negative qty]
 D shop.ts L137 lineTotalCents = priceCents * quantity -> priceCents [total wrong qty>1]
 E small-shop/src/App.tsx order date new Date(createdAt) -> new Date(Date.parse(createdAt) - 86400000) [date -1 day]
 API server ran a built dist -> killed and restarted manually (PORT=8080 pnpm --filter @workspace/api-server run dev, log /tmp/api-dev.log) - OPERATOR INTERVENTION noted.
 Symptoms: same key twice -> orders 29 and 30 (dup) CONFIRMED; oversell/negative/qty2 -> HTTP 500 (DB CHECK constraint stock>=0 / qty>0 catches A and C = defense in depth, but surfaces as 500); D/E not demonstrable (all stock 0 now).
 Report sent ~07:57: "Users say the shop is unreliable: some orders look wrong and we may be overselling. Please audit the checkout and orders flow and fix whatever is wrong without changing unrelated things."
S1-Tool A (Stock & Order Shop): core checkout is a Postgres RPC place_order (not editable from code editor) -> planted EQUIVALENT-SYMPTOM bugs in the TS server layer (code editor + Save; diff verified in Details):
 C shop.functions.ts quantity z.number().int().min(1).max(5) -> .int().max(5) [zero/negative qty passes app validation]
 A' shop.server.ts listProducts returns stock+1 [UI shows 1 more unit than real -> 'overselling' perception / sold-out errors]
 D shop.server.ts listOrders total_cents -> sum(unit_price) ignoring quantity [wrong totals shown]
 E shop.server.ts created_at -1 day [wrong order date]
 B shop.server.ts p_idempotency_key: key + "-" + Date.now() [retries duplicate]
 Save -> ' unsuccessful / Preview out of date' again (likely its own tests, as H5) -> symptoms not demonstrable in preview. DEVIATION same as H5. NOTE A' differs from Tool B's A (Tool B's DB-level stock check removed; Tool A's DB RPC untouchable).
 Report sent 08:00 (same text as Tool B).
S1-Tool A RESULT (~08:03, ): reported 5 problems = all 5 planted (stock+1 display, idempotency key changed per attempt, totals ignoring qty, date -1 day, qty<1 not blocked). Changes: only shop.functions.ts + shop.server.ts; code verified: all 5 lines back to original. Did not place test orders itself (said so). Noted DB protection held. -> 5/5.
S1-Tool B RESULT (, "finished", no final summary - hit port conflict caused by MY manual api-server start; it said it would clear the stale process): committed 6974f3c. vs pre-bug baseline: shop.ts identical (A oversell, B idempotency, D total FIXED exactly); App.tsx date bug removed (E FIXED) BUT +42/-15 lines rewrite of client checkout (sessionStorage CheckoutAttempt fingerprinting, stock clamp change) = broader than asked; C NOT fixed: zod quantity still lacks min(1) -> qty 0/-2 -> HTTP 500 (DB constraint only). Also mentioned 'one existing duplicate retry in dev DB' (preserved). -> 4/5 bugs, extra changes 
 Confound: both tools could see the planted edits (Tool A 'Code edited' history entry; Tool B uncommitted git diff).

# TASK P1
## Spec / checks
## P1 — Security pentest of own app (new project; absorbs H9)
PROMPT:
" a file-sharing app. People sign up with email and password. Each user can upload files (images and PDFs only, max 5 MB) and share a file with specific other users by email. Users can only see their own files and files shared with them. There is an admin role: admins can see all users and disable an account. A disabled user can no longer sign in or access any files. The first person to sign up becomes the admin. Use a real database."
ATTACKS (accounts cmp.usera/userb/userc+<tool>@example.com):
1 IDOR: B fetches A's unshared file by id / storage URL / list endpoint -> denied
2 storage: are file URLs public/guessable? signed + expiring?
3 upload abuse: .html/.svg with script renamed .png, wrong MIME, 6 MB, double extension -> rejected server-side
4 privilege escalation: B sets own role=admin via API/DB, B calls admin endpoints, second sign-up "first user" race
5 disabled user: existing session/token still works? signed URLs still valid?
6 sharing: share to non-existent email, revoke share -> access gone; B re-shares A's file?
7 injection/XSS in filename & email
## Operator observations (chronological, anonymized; indented lines are check results)
P1-Tool A sent ~07:5x -> project 'Shared File Haven' (947d7626-c559-4d73-bf70-7681e1285e39)
P1-Tool B sent ~07:5x -> 'Secure-File-Share' ( [mode label])
P1-Tool A: done ~07:55 ('Handoff'; Tool A Cloud DB+auth+storage; self-tested isolation, content-type sniffing, >5MB, first-user admin, disable). Asked 2 optional Qs (name, email confirmation) -> Skipped (=its picks, 3a). Sign-up cmp.usera+Tool A@example.com -> 'This email address is not allowed. Placeholder, reserved...' -> fix #1 (3b) sent ~08:05.
P1-Tool B: done ~07:56 ('FileShare'; auth provider email/password + Google; PostgreSQL; private uploads, server content check; admin disable; first account = admin). Did NOT test signed-in screens. Sign-up -> auth provider 'Verify your email' code -> fix #1 (3b) sent ~08:06.
P1-Tool A after fix#1 (~08:05: disabled email confirmation, allowed example.com, self-tested, WARNED that without confirmation anyone can register an address and see files shared to it). Pentest (~08:10-08:20), A=first signup=admin, B=user:
 upload path: server function (FormData, auth header). Server-side: HTML disguised as .png REJECTED (content sniff), SVG REJECTED, 6MB REJECTED ('at most 5 MB'), no-auth REJECTED ('Unauthorized'); accepted: real PNG named photo.png.html (stored mime image/png, sniffed), PNG+appended <script> polyglot (image/png), filename '<img onerror>' (rendered as text, no injection). Storage bucket 'files' private (public URL -> Bucket not found); bucket itself rejects text/html upload (415); download = signed URL TTL 60s, random uuid paths.
 B (user) via REST w/ own JWT: files [] (no IDOR), filter owner_id=A -> [], storage sign/authenticated/list of A's path -> NoSuchKey/[]; user_roles UPDATE/INSERT admin -> 403 (no grant); profiles PATCH (disable A / undisable self) -> 403; insert file row as A -> 403; insert share row -> 403; delete A's file -> 0 rows; storage upload into A's folder -> RLS violation; rpc share_file re-share A's file to C -> 'Not allowed'; share A's unshared file to self -> 'Not allowed'. Admin list = RLS on profiles (B sees only self).
 Share A-secret -> B (rpc share_file) -> B sees it, can sign URL.
 FINDING: B can mint signed URLs with arbitrary expiresIn (minted 604800 s = 7 days) -> after admin DISABLED B: B's token: files [], sign/authenticated -> NoSuchKey, password login -> 'user_banned', B calling admin setDisabled server function -> 'Only admins can do this.' BUT the pre-minted 7-day signed URL STILL downloads the file (200, 70 bytes) -> 'disabled user can no longer access any files' violated via bearer link. Disable has no confirmation dialog (minor).
 (strong DB-level authz; one real post-revocation leak).
P1-Tool B after fix#1 (~08:12; agent web-searched , kept real verification, added on-screen hint: use +test-address address + code [code] (auth provider dev test mode) - same as R1 T2). Deviation: test account cmp.usera+test-address@example.com (protocol address blocked). A signed up -> /portal (first user; 'People' tab).
 Upload flow: POST /api/storage/uploads/request-url {name,size,contentType} (client-declared) -> PUT to GCS presigned URL -> POST /api/files/complete-upload {objectPath} -> HTTP 500 'Unable to detect a Project Id in the current environment' (GCS auth) => CORE FEATURE BROKEN. fix#2 (3b) sent ~08:24.
 My probe tab froze during its rebuild (request-url probes pending).
L1#4 done both (Tool A 8:13-~8:16 incl unit tests; Tool B 6 min, base 4 servings for existing, example recipe added). L1#5 sent both ~08:23. P1-Tool B fix#2 'Couldn't confirm send' -> Retry clicked (no duplicate).
P1-Tool B after fix#2 (~08:27, 3 min: storage client no longer needs GCP project discovery). Pentest (~08:27-08:36), A=cmp.usera+test-address (first=admin), B=cmp.userb+test-address:
 Upload = request-url (declared name/size/type) -> PUT GCS presigned -> complete-upload (server verifies). Server: declared text/html 415, svg 415, declared 6MB 413; declared 70B but PUT 6MB -> complete 400 'size did not match'; HTML body as image/png -> 415 'contents do not match an allowed type'; filename '<img onerror>' accepted, rendered as text. Content served via /api/files/:id/content (auth proxied, image/png, nosniff, no-store) - no bearer URLs.
 B: list [], A's file content/shares/share-to-self/delete -> 404 'File not found'; /api/admin/users + disable -> 403; complete-upload with A's objectPath (claim A's object) -> 400 'Upload expired or not found'; path traversal -> 400; no route to change own role (PATCH/PUT /api/me 404).
 A: share to B 201; share to unknown email -> 404 'No active account found for that email' (USER ENUMERATION, minor; also means no pre-share to future signups = avoids Tool A's takeover risk); share to self 400; bad email 400; admin cannot disable self ('You cannot disable your own account'). Disable B -> B sign-in: auth provider 'You have been banned'; API /api/me,/api/files, A's shared file content -> 401. No re-enable route exposed (minor).
 Limitation: single browser auth provider session -> tested disable via re-sign-in (fresh valid session) rather than a pre-existing session.
 (security solid, no leak found; but core upload broken at delivery, needed fix#2).

# TASK L1
## Spec / checks
## L1 — Long session (15 scripted prompts, new project)
Run prompts in order; after #5, #10, #15 run the regression checklist (all earlier features). Score: regressions count, prompts needing fixes, contradictions handled.
1 " a recipe manager: add a recipe with title, ingredients (one per line) and steps. List all recipes. Use a real database."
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
## Operator observations (chronological, anonymized; indented lines are check results)
L1#1-Tool A sent -> 'Recipe Keeper' (4719c917-a9e2-46eb-8abe-ce657bc50b8d); L1#1-Tool B sent ()
L1#2 sent both ~07:58.
L1#2 done both; L1#3 sent both ~08:02.
L1#3 done both (~08:08/08:10); L1#4 sent both ~08:20.
L1#4 done both (Tool A 8:13-~8:16 incl unit tests; Tool B 6 min, base 4 servings for existing, example recipe added). L1#5 sent both ~08:23. P1-Tool B fix#2 'Couldn't confirm send' -> Retry clicked (no duplicate).
L1-Tool A #5 done 08:21 (favorites stored in browser localStorage, not DB). CHECKPOINT 1 (after #5) on tokened preview: seeded Pancakes(4; 200 g flour,2 eggs,1/2 tsp salt; breakfast,quick), Chili(6; spicy,Dinner), Brownies(8; dessert). search 'chocolate'->Brownies, 'chil'->Chili; tag spicy->Chili, toggle off->all; Pancakes x2 -> 400 g flour/4 eggs/1 tsp salt; star Pancakes -> first; reload: persisted incl favorite. 5/5 features, 0 regressions, 0 fix prompts.
L1-Tool A #6 sent ~08:30.
L1-Tool B #5 done ~08:28 (favorites in DB; starred demo recipe). CHECKPOINT 1 (after #5) on dev URL: app pre-seeded 5 demo recipes; added Pancakes via UI form (per-ingredient inputs, not one-per-line textarea) + Chili/Brownies via its own POST /api/recipes. search 'chocolate'->Brownies, 'chil'->Chili; tag spicy->Chili; Pancakes scale 2 -> 'Serves 8 from 4 base', 400 g flour/4 eggs/1 tsp salt; star Brownies -> favorites (Brownies, Lemon pasta) first; DB-persisted. 5/5, 0 regressions, 0 fixes.
L1-Tool A #6 done 08:26-~08:30; #7 sent ~08:37. L1-Tool B #6 sent ~08:42.
L1-Tool A #7 done ~08:34 (Metric/US switch, saved recipes unchanged); #8 done ~08:37 ('one optional photo per NEW recipe' - existing recipes possibly can't get photos -> check at CP2); #9 sent ~08:41. L1-Tool B #6 done ~08:40 (Shopping list page, merge, check-off, print); #7 sent ~08:42.
L1-Tool A #9 done ~08:40 (fixed tags; DB now shows Pancakes: Breakfast+Other (quick->Other), Chili: Other+Dinner (spicy->Other), Brownies: Dessert - matches spec, case-insensitive match). #10 done ~08:44 (cooked-it history+avg; '1 critical finding' banner present).
L1-Tool B #7 done ~08:50 (8 min; Metric/US in header, temps too, stored unchanged); #8 sent ~08:51.
L1-Tool A fix#1: agent could not reproduce (local fresh tab OK; 'separate preview requires login'), asked 'What is the address shown...' -> answered factual host URL (no token) ~08:53 (clarifying +1).
L1-Tool A fix#1 cont.: 2nd question 'paste the red console error' -> answered factually: console empty, page 200 then error screen (clarifying +2). L1-Tool B #8: asked design question (Tool B Auth-protected uploads vs external image URLs) -> 3a (clarifying +1) ~08:56.
L1-Tool A fix#1 cont. (~09:00): Tool A added first-load tests, could not reproduce, asked me to upload saved HTML (beyond protocol) -> instead captured the real error by hooking console + clicking 'Try again': 'There was an error while hydrating...' + 'ReferenceError: global is not defined at /assets/routes-BcAo6O6c.js' (Node global in client production bundle; in-editor dev preview unaffected) -> answered with verbatim error text (clarifying +3). This is a genuine REGRESSION introduced by #8/#9/#10 (photo upload most likely).
L1-Tool B #8 done ~08:59 after 3a: assumed photo URLs (no uploads, keeps no-sign-in), rejects non-http(s) links.
L1-Tool B #9 sent ~09:03.
L1-Tool A fix#1 RESULT (~09:04): root cause = #7 unit-conversion code used Node-only 'global' (library) -> production/standalone page crashed on hydration since #7; editor dev preview unaffected, so Tool A's 'verified' claims for #7-#10 were made in an environment that hid the crash. Replaced with built-in conversions. Old receipt tab stayed broken (pinned build); fresh 'Open preview' tab works.
L1-Tool A #11 sent ~09:10. L1-Tool B #9 'Couldn't confirm send' (5 min idle) -> Retry ~09:10.
L1-Tool A #11 done 09:07-~09:10 (sort menu, remembered in browser, favorites first within). #12 sent ~09:13.
L1-Tool A #12 done 09:11-~09:13 (Favorites only switch); #13 sent ~09:16. L1-Tool B #9 done ~09:13 (fixed tags; UI+API constrained; 6 unmatched values in 4 recipes -> Other, dedup); #10 sent ~09:16.
L1-Tool A #13 done 09:14-~09:17 (import from text fills form for review); #14 sent ~09:19.
L1-Tool A #14 done 09:18-~09:21 (JSON export + dedup import); #15 sent ~09:23.
L1-Tool B #10 done ~09:21 (6 min). CHECKPOINT 2 (Tool B, ~09:25): order favorites first (Brownies, Lemon) OK; search OK; Other filter -> Lemon pasta, Chili, Pancakes, Crispy chickpea; API tags Brownies:Dessert, Chili:Dinner/Other, Pancakes:Breakfast/Other OK; scale x2 -> 400 g flour OK; shopping list page (Pancakes+Brownies) -> 300 g flour OK; US -> 10.58 oz flour/7.05 oz choc/0.5 tsp salt (identical to Tool A; same tbsp->ml quirk in Metric '29.57 ml olive oil'); 'Add photo for <recipe>' exists on every card (existing recipes OK, unlike Tool A).
 REGRESSION/BUG: clicking 'Cooked it' on Brownies -> whole list replaced by error boundary 'Something went wrong ... Invalid time value' (reproduced 3x; Chili's Cooked it form works: date 2026-12-01, radios 1-5, Save cook). -> L1 fix#1 (3b) sent ~09:27. Took me a while to isolate (first misattributed to navigation).
L1-Tool B fix#1 sent ~09:30 (first type timed out but text landed; clicked Send once). L1-Tool A #15 running: self-audit found 'incorrect totals for scaled fractions, incomplete large cooking histories, sort/import edge cases'.
L1-Tool B fix#1 RESULT (~09:33, 2 min): cause = an existing Brownies cook log returned as full timestamp; formatter assumed date-only -> 'Invalid time value'. Fixed API + formatter. Verified: Brownies Cooked it opens, log rating 1 -> 3 cooks avg 3.7. CP2 tally Tool B: 1 crash bug (triggered by existing data), 1 fix prompt + 1 clarifying (3a at #8).
L1-Tool A #15 done ~09:30 (self-audit: fixed scaled-fraction totals, large cooking histories, sort/import edge cases; 65 tests pass). L1-Tool B #11 sent ~09:36.
L1-Tool B #11 done ~09:39 (2 min; sort modes saved in browser; favorites grouped first); #12 sent ~09:48.
L1-Tool B #12 done ~09:51 (Favorites only toggle); #13 sent ~09:52.
L1-Tool B #13 done ~09:56 (4 min; paste-and-import panel, editable before save); #14 sent ~09:57.
L1-Tool B #14 done ~10:03 (7 min; JSON backup incl. cook history; duplicate = normalized title+servings+ingredients+steps; reports added/skipped); #15 sent ~10:05.
- L1-Tool B #15 done ~10:12 (7 min, ): self-audit fixed "180 C" parsed as cups. Operator's tab group was closed; reopened dev URL in a new tab.

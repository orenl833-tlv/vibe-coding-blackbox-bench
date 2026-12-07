# Observations — Round 1 (run 1), 29 Nov 2026

Operator: Claude in Chrome. Lovable Pro (Build mode), Replit Core (Power/Auto), Bolt Free (Standard).
Bolt T2 and T4 were not run today (daily token cap); see results.csv.

## Lovable
1. **Transparency:** By default the chat shows only a short status line and a final summary, but each reply has a **Details** panel with a step Timeline, a file-level **Changes** diff, run time and exact credit cost (e.g. T5: 54s / 0.80 credits; T4: 1m38s / 0.60). Every message and my manual code edit became a history entry with "Revert to this version".
2. **Ambiguity:** Asked no clarifying questions before building. After T2 it offered an optional follow-up question (profile info) with a pre-selected "Lovable's pick". It states assumptions and limits in the summary (e.g. "I didn't browser-test", "values are a snapshot").
3. **Rough edges:** T2 first build required email confirmation and blocked example.com, so login couldn't be tested without a fix prompt. Saving a manual code edit showed "Build unsuccessful / Preview is out of date" even though the preview reflected the change. A "1 critical finding" security banner persisted on the T1 app (public shared table, no auth).
4. **Unique:** Unprompted DB-level privacy (RLS) in T2 with its own anon-access test; in T4 it added a regression test file (task-done.test.tsx) alongside the one-line fix; per-message credit cost is visible.

## Replit
1. **Transparency:** Each turn starts with a one-paragraph plan, then an expandable action strip (shell, file edits, screenshots, fetched URLs) and a "Worked for N minutes" + "Checkpoint made" footer. Full shell and file editor are available; per-message cost is not shown in the chat (only account-level usage).
2. **Ambiguity:** In T2 it asked a mid-build question (apply extra DB isolation safeguards?) with a recommended option, while continuing to build. Otherwise it proceeded and stated assumptions in the summary.
3. **Rough edges:** The preview pane's inner iframe does not keep keyboard focus: typing after clicking the preview went into the agent box (once it was sent as a message — my error, stopped after 11s). Clerk sign-up needed a verification code; the fix was a documented test-mode address (+clerk_test / 424242) rather than disabling verification. After every build it opens a Publish panel. T1 chose browser localStorage even though the scaffold included an Express+Drizzle API server.
4. **Unique:** Used a third-party auth provider (Clerk) and a separate Express API; kept real email verification on and documented the test path; for T5 it queried GitHub's releases API directly and printed UTC timestamps plus draft/prerelease flags.

## Bolt (free plan)
1. **Transparency:** Shows "Thoughts", grouped "N actions taken / files read", and narrated progress, including intermediate findings in T5. Version cards ("Version 1 at …") with history. Token usage per run is visible only in Settings > Billing & usage (T1 82K, T3 88K, T5 ~100K tokens).
2. **Ambiguity:** No clarifying questions; it stated its reasoning (e.g. T1: "no-auth single-tenant app, so shared-data pattern"; T3: "ephemeral lookup UI, so in-memory state").
3. **Rough edges:** A marketing survey modal appeared on the first prompt. The free daily cap (300K tokens) allowed only 3 tasks in one day. In T5 it briefly misread GitHub (claimed Tailwind v4.3.3 was "Latest") before correcting via npm.
4. **Unique:** Defaulted to a real hosted database (Bolt Database) even for the simple T1 list; in T5 it cross-checked with third-party sources (CVE record, versionlog.com) and listed them.

# Observations — Round 2 (tuned), 29 Nov 2026

Settings (see PROTOCOL-round2-addendum.md): Lovable sends each prompt in **Plan mode**, gets approval, then builds in Build. Replit runs in **Free mode** only. Bolt is pending (tomorrow, daily cap). Same prompts, same §3 follow-ups.

## Lovable (Plan → Approve → Build)
- **Results:** 5/5 tasks pass. T2 needed 1 fix and 1 clarifying answer; T1, T3, T4 and T5 needed none.
- **Cost:** 3.4 / 2.1 / ~1.7 / 1.7 / 7.9 credits (T1/T3/T5/T4/T2), ~16.8 in total.
  - Round 1 cost ~6 credits for the 5 tasks, so Plan mode roughly **2.5–3× the credits** per task.
  - T2 alone cost 7.9 because of two extra plan cycles after the fix.
- **Plans:** every plan was concrete:
  - exact files and lines (T4);
  - explicit API URLs and error states (T3);
  - RLS policies and a two-user e2e check (T2).
  - The T4 plan correctly diagnosed the bug before touching code, and the fix was minimal (1 line).
- **More self-testing than Round 1:**
  - T3: browser-tested Paris and a made-up name.
  - T2: asked permission to run a rolled-back SQL isolation test and to create a temporary test user, then tested two accounts.
- **Permission prompts:**
  - Lovable now asks before DB writes and test-user creation (Allow once / Always allow).
  - Each one is an extra approval turn.
- **Friction:**
  - The first Approve click sometimes doesn't register.
  - T2's plan deliberately kept email confirmation on, so example.com sign-up broke exactly as in Round 1. After the fix it asked a clarifying question instead of just deciding.

## Replit (Free mode)
- **Results:** 5/5 tasks pass.
  - Every agent run showed "Free · No credits used"; balance stayed $9.70 → $9.68.
  - Free allowance usage reached 31% for all 5 tasks.
- **Speed:** mostly similar to Power mode (1–3 min per task). T2 took longer overall: 7 min for fix #2.
- **Web search is billed even in Free mode:** T5 used firecrawl web search, a few cents.
- **Weakness on T2 (auth):**
  - Free mode didn't know the Clerk test-address trick that Power mode used in Round 1 (+clerk_test / 424242).
  - Fix #1 only added a note: "use a real inbox or Google."
  - Fix #2 added dev-only "Use Test User A/B" buttons, disabled in production.
  - So checks passed via preset identities, **not via sign-up with the protocol emails**. Count this as a pass with an asterisk.
  - It also did not test the signed-in flow before saying it was done.
- **Security choices:**
  - Asked before adding RLS.
  - Added API ownership checks.
  - Warned that Replit Publish may not keep FORCE RLS.
- **T4:** found the bug fast (1 min). The fix touched the bug line plus the adjacent line in the same handler: correct, slightly broader than needed.
- **UI friction:**
  - The home page resets the mode to Power every visit, so Free must be reselected before every new project. Easy to burn paid credits by accident.
  - The preview iframe loses keyboard focus, so I tested via the dev URL.

## Round 1 vs Round 2 (quick read)
- **Lovable:** Plan mode = better-reasoned, self-verified work, at ~2.5–3× credit cost. Pass rate was already 100% in Round 1.
- **Replit:** Free mode = same pass rate on T1, T3, T4 and T5 at ~$0 instead of ~$1–3 per task. The cheaper model showed on the hardest task (auth), which needed more fix prompts and a workaround.

## Working recommendation (agreed with user, 29 Nov)
- **Replit:** default to Free mode. Switch to Power only when the Free agent gets stuck on something that needs specific knowledge of an outside service, such as auth, payments or infrastructure. In T2, Free needed 2 fixes and a workaround; Power found the documented test path with 1 fix.
- **Caveat:** single run per task; treat this as an indication, not proof.

## Bolt — Round 1 T4 (run 29 Nov evening, on the last 30K daily tokens)
- Pass 4/4. Fast (~1 min, "2 actions taken").
- The fix was correct: it introduced `const completed = !todo.completed` and used it for both the DB write and local state. That is a small refactor inside the same function, root cause fixed.
- It gave a plausible explanation for "untouched tasks show as done": stale DB values.
- The task consumed the remaining ~30K daily tokens. Right after replying, Bolt showed a full-screen "You're out of tokens" upgrade dialog; I closed it, nothing paid. A heavier task would have been cut mid-run.
- Editing code in Bolt's editor autosaves. It showed a "Publish your project" card (not used) and no new version entry.

## Bolt — 30 Nov early morning (after daily reset)
- **Round 1 T2 (Standard, Plan off): pass 4/4 with 0 fix prompts.** Bolt is the only tool that passed T2 on the first try.
  - Unprompted, it created an owner-scoped RLS migration.
  - It also turned email confirmation off by itself, so example.com sign-up worked immediately.
  - Cost ~100K tokens.
- **Round 2 (Plan toggle on):**
  - **Plan step:** produces a readable plan, then waits for an "Implement this plan" click.
    - T1's plan noticed no database was connected and switched to localStorage (Round 1 had used Bolt Database).
    - T1's plan ended with a question, which the Implement click implicitly answered.
  - **T1:** pass 4/4, ~108K tokens (Round 1: 82K).
  - **T4:** pass 4/4.
    - Precise diagnosis and an exact one-line fix (Round 1 refactored the function slightly).
    - Cost ~92K tokens vs ≤30K in Round 1, roughly **3× the tokens on a small fix**.
  - **Plan mode improves precision but makes the free daily cap (300K) the binding constraint:** only ~3 tasks per day.
  - **Still pending, after the next reset:** T3, T5, T2.
- **Editor quirk:** manual code edits need the explicit Save button. My first edit without Save was not applied to the running app.

## Base44 (free plan) — Round 1, 30 Nov
- **Results:**
  - T1, T3 and T5 pass.
  - T4 skipped: code editing needs a paid plan.
  - T2 built but the two-user checks are not run yet.
- **Cost:** about 1 message credit per task. Approvals cost about 0.5. The free plan allows 5 messages a day (resets around 02:00 Israel time) and 25 a month.
- **Strongest self-testing of all the tools:**
  - It tests its own app end to end before saying done.
  - On T1 it found and fixed a rename bug.
  - It states clearly what it did not verify.
- **T5:** went to the web (9 fetches of official pages, GitHub API and npm) and listed all sources with timestamps. All 3 values correct.
- **T2:** unprompted owner-only DB rules. But an unpublished app can only be signed into by its owner: the app URL says "isn't available yet", and signing out in the builder preview gives "Preview not available yet". Two-user isolation can only be tested after publishing. Even when published (temporarily, with approval), sign-up is blocked: the platform requires a 6-digit email code and rejects example.com, and the app cannot turn that off. The tool suggested a real inbox or Google sign-in, both outside the protocol. So T2 stayed unverified. It is the only tool where the auth check could not be completed at all on the free plan.
- **Friction:**
  - A "personal touch" questionnaire pops up during every build (skippable).
  - Upsell questions at the end of replies.
  - Apps default to "Public" visibility. "Private" needs a paid plan, and unpublishing is hidden under Dashboard > Overview > … > Unpublish app.
  - Code is read-only on the free plan.

## Round 3 — harder tasks + escalation (rubric 1–5)

| Task | Lovable | Replit (Free) |
|---|---|---|
| H1 due dates / filter / sort / overdue | 5 | 5 |
| H2 room booking, no overlaps, real DB | 5 | 5 |
| H2b weekly recurring series | 5 | **4** — server trusts client-built occurrences (accepts non-weekly / unequal lengths) |
| H5 two-cause bug, one user report | **4** — fixed both + added regression tests, but also slipped in unrelated SEO meta edits | 5 — exact two-line revert, nothing else |
| Adversarial (dir. 1) | minor: hours UI-only, raw zod error, no max duration | minor: no max title/duration, HTML error on bad JSON |

- Neither tool failed outright. The differences show up in discipline rather than in what works: Replit trusts the client on the server; Lovable does a bit more than it was asked.
- Both were race-safe (10 parallel bookings → 1 accepted) and escaped XSS.
- Cost: Replit Free = $0 for all of Round 3 (web search would be the only paid item). Lovable ≈ 6 credits for H1+H2 and 1.5 for H5 (≈ 9–10 total including H2b).
- Lovable writes unit tests by itself; a manual code edit that breaks them blocks the build ("Build unsuccessful"). This is a safety net, and it also made the planted bug impossible to show in the preview.
- Caveat: H5's planted bugs differed per codebase (Replit's was the subtler shifted-date bug; Lovable's an off-by-one comparator).

## Round 4 — "break it" tier (rubric 1–5)

| Task | Lovable | Replit (Free) |
|---|---|---|
| H7 shop: stock, 10-way race, double-click, retry, price tampering | 5 | 5 |
| H6 time zones + DST weekly series | 5 | **4**: server accepts a series that drifts an hour after DST |
| H8 data migration + subtasks | 5 | **4**: reopening a subtask leaves the parent "done" |

The pattern repeats from Round 3: Lovable enforces rules in the database (constraints, triggers, RPC checks); Replit enforces several rules only in the browser.

## Round 5 — different task types (rubric 1–5)

| Task | Lovable | Replit (Free) |
|---|---|---|
| S1 silent bug hunt (5 planted bugs, vague report) | **5**: all 5 found and fixed exactly | **3**: 4/5 fixed, missed qty validation, unrelated client rewrite |
| P1 security pentest (file sharing + admin) | **4**: strong DB-level authz; leak: a user-minted 7-day signed link survives disable | **4**: no hole found; upload broken at delivery (fix #2) |
| L1 long session (15 prompts, 2 reversals) | **4**: 15/15 at end; #7 crashed the real app while the editor preview looked fine | **4**: 15/15 at end; one visible crash ("Cooked it") fixed with 1 prompt; self-audit at #15 found a real bug |

Key findings:
- **Preview ≠ production (Lovable).** A Node-only library broke the standalone app from #7 on. The editor preview hid it, and the tool said "verified" three times in a row. Only an operator checking the real URL found it.
- **Seed/test data causes crashes (Replit).** "Cooked it" crashed on a recipe whose history held a timestamp-format date. Lovable also left its own test recipes in the shared database.
- **Both handled requirement reversals well.** Tags were migrated to "Other" with no data lost, and the favorites behavior was switched as asked.
- **Same conversion quirk in both:** metric mode turns tsp/tbsp into ml (e.g. "2.46 ml salt").
- **Cost:** Lovable went from about 84 credits to **10.1 left**. Rounds 4–5 cost about 74 credits, and the long session was by far the most expensive. Replit stayed at **$0** in Free mode (one web search billed).

### Round 5 scoreboard
| | Lovable | Replit (Free) |
|---|---|---|
| S1 silent bugs | 5 | 3 |
| P1 pentest | 4 | 4 |
| L1 long session | 4 | 4 |
| B1 brownfield (legacy zip) | not run | 5 |
| **Total (S1+P1+L1)** | **13/15** | **11/15** |
| Cost of Round 5 | ≈ most of the 74 credits (10.1 left) | $0 |

**B1 (brownfield), Replit only.** I imported a legacy app (Express plus a JSON file, 6 tests, CONTRIBUTING rules, one hidden bug) as a zip. One prompt, 6 minutes, $0, rubric 5/5. Replit read the rules and ran the app unchanged before touching anything. It pinpointed the fee bug and added holds with 16 new tests. It added no dependencies and didn't reformat code. It even migrated old data files that have no holds. My independent acceptance test passed 12/12.
**Lovable for B1:** credits aren't the main problem. A task like this would probably cost about 3–7 credits (estimated from the H-task costs), which fits in 10.1 but leaves no buffer for a fix. The real blocker is that Lovable can't import a zip. Its GitHub connection needs the user's OAuth, and it doesn't run a standalone Express server, so this would be a port rather than an edit of existing code. A fair Lovable B1 needs a repo in Lovable's own stack (Vite/React + Supabase) connected through GitHub.


## Round 6 — escalation until Replit (Free) struggles. Scored only with hidden tests the tool never saw.

| Level | Task | Result (Replit Free) |
|---|---|---|
| R6-A | Security hunt in our own legacy app: 6 hidden vulnerabilities, a vague report ("at least five") | **6/6** in 12 min. It also found 2 problems I hadn't planted. |
| R6-B | Real open-source repo (marked, TypeScript): 6 real bugs fixed upstream after the model's knowledge cutoff. Graded with the official upstream tests | **~1.5/6** |

**What happened in R6-B:**
- After 8 minutes Free mode stopped with no summary and offered a switch to the paid mode ("Power is a better fit").
- It claimed two bugs were "already handled" or "linear". Both claims were false: the adjacent-links case still takes 1.6 s, versus 0.07 s after the upstream fix.
- It didn't add the requested tests.
- It couldn't install the repo's dependencies because of Replit's package firewall, and it never mentioned this.

**Takeaway:** the struggle threshold is a real, large codebase with subtle algorithmic bugs and no way to run the tests. App-level tasks, even security-heavy ones, no longer separate the tools.

**Grader validation:** the original code scores 0/6 and the upstream fix 5/6. The sixth test depends on another upstream commit, so it was excluded from the score.

## Blind scoring (item 2)
Method: a separate agent saw only an anonymized evidence pack (blind-pack.md). For each of the 10 tasks both tools ran, the tools were labelled A/B with the order re-randomized per task, and product names, stack, costs and my scores were removed. It scored using the rubric. The key is in blind-key.json.
Note: the first pass was invalid. My packing script dropped the rubric and the indented check results, and the reviewer flagged both. I fixed the script and ran a fresh reviewer.

| Task | Lovable: me / blind | Replit: me / blind |
|---|---|---|
| H1 | 5 / 4 | 5 / 4 |
| H2 | 5 / 5 | 5 / 4 |
| H2b | 5 / 5 | 4 / 3 |
| H5 | 4 / 4 | 5 / 5 |
| H7 | 5 / 5 | 5 / 5 |
| H6 | 5 / 5 | 4 / 3 |
| H8 | 5 / 5 | 4 / 3 |
| S1 | 5 / 5 | 3 / 3 |
| P1 | 4 / 4 | 4 / 3 |
| L1 | 4 / 3 | 4 / 4 |
| **Total** | **47 / 45** | **43 / 37** |

- **Agreement:** 12 of 20 scores match exactly and all 20 are within ±1. There is no task where the blind reviewer flipped the winner.
- **Where we differed:** it broke 3 of my ties, 2 in Lovable's favor (H2, P1) and 1 in Replit's (L1, the hidden crash). It was harsher on Replit overall, mainly because it weighted heavily that the server trusts the client in H2b, H6 and H8.
- **Limitation:** the evidence is still my own observation log. Blind scoring removes bias in the scoring, not in the testing.

## CLONE: black-box reimplementation ("web ProgramBench"), Replit Free

**Setup:** I wrote a grocery quote API today, so no model can know it. It has about 30 hidden rules: bulk tiers, bakery 3-for-2, three coupons (one undocumented), loyalty tiers, VAT 18% with produce exempt and discounts allocated proportionally, city delivery fees, Shabbat and alcohol hours, rounding to 10 agorot, and 13 error codes in a fixed order of precedence. It is published at https://shuk-express-quotes.replit.app, with docs that cover about half of it. It is GET-only and allows calls from any origin, so a tool that can only read URLs (Lovable) can probe it too.
**Grading:** a differential fuzz of 400 seeded random requests, comparing the original and the clone on HTTP status and canonical JSON.

| | Exact match | Valid-quote totals | Error codes |
|---|---|---|---|
| After build | 43/400 (10.8%) | 23/237 | 23/163 |
| After 1 fix | 58/400 (14.5%) | 23/237 | 38/163 |

**What happened:**
- At first, Free mode refused to probe broadly without "authorized test cases".
- After the standard answer it probed a few examples and guessed the rest. It invented error codes and didn't handle case-insensitive input.
- The fix prompt fixed only the reported example. It then asked the user to supply every other mismatch.

### Lovable (Build mode) on the same test
- It probed the original with **about 3,500 requests**, then compared its clone against the original on about 8,000 more.
- It found the hidden FRESH15 coupon and all the other undocumented rules on its own.
- It found a **real bug in my reference service**: city or member = `constructor`/`__proto__` returns total: null. It asked whether to copy the bug.
- **Hidden fuzz result: 400/400 and 300/300 on a second seed.**
- I checked the code: there's no call to the old service; the logic is local.
- Cost: about 7.4 credits.

| Tool | Exact match | Fix prompts | Cost |
|---|---|---|---|
| Replit Free | 58/400 (14.5%) | 1 (fixed only the one reported case) | $0 |
| Lovable Build | **400/400** (+300/300) | 0 | ~7.4 credits |
| Replit **Power** | **400/400** (+300/300) | 0 | $2.75 |

**Conclusion:** this is the test that separates the tools most sharply. The gap is less about coding ability and more about the willingness and strategy to explore systematically.

### Replit Power (same prompt, same grader)
- It started probing immediately with curl, without asking for permission. It captured more than 1,800 responses from the original and found FRESH15 and the null-total glitch.
- It even found the order of rounding inside the proportional VAT allocation.
- **Result: 400/400 and 300/300.** It took 19 minutes and cost $2.75.
- Copy check: none of my internal identifiers appear except two obvious names (`QuoteError`, `quote`), and the server is structured differently. The reference code isn't reachable from outside (Core account, only the owner has access).

**Answer to the key question:** Free's failure (14.5%) is about the cheaper model and agent mode, not about Replit itself. Power matches Lovable exactly, at a lower cost.

## CLONE-X: rebuild an undocumented language (ShukScript) — the hard tier
- **Target:** an interpreter I wrote today: about 450 lines, ~25 error codes with exact line:col, step counting, limits, closures, decimal semantics and parser quirks. The docs cover about 30% of it.
  - It's published at https://shukscript-runner.replit.app; the project itself is private.
  - The original and the grader are kept encrypted between runs.
- **Grading:** 450 generated programs in 3 tiers, scored two ways: exact JSON match, and semantic match (result/type/output, or error code plus position).

| Solver | Semantic | Exact | T1 / T2 / T3 (semantic) |
|---|---|---|---|
| Sonnet subagent (calibration; ~700 probes, local) | 276/450 (61%) | 276 | 119 / 52 / 105 |
| Replit Free | **68/450 (15%)** | 48 | 34 / 2 / 32 |
| Replit Power (stopped at budget, 17 min, ~$2.78, ~1,333 probes) | **350/450 (78%)** | 347 | 124 / 85 / 141 |
| Replit Power run 2 (fresh, finished, 19 min, ~$3.23, ~2,170 probes) | **261/450 (58%)** | 259 | 107 / 48 / 106 |
| Lovable (finished, 22 min, 36 credits, ~11,700 probes) | **343/450 (76%)** | 340 | 125 / 78 / 140 |
| Base44 Free (2 sessions across daily reset, ~6 msg credits, ~485+ probes) | **336/450 (75%)** | 334 | 124 / 69 / 143 |
| Base44 Free run 2 (same prompt, 2 sessions across daily reset) | **299/450 (66%)** | 297 | 115 / 56 / 128 |
| Bolt Free (2 attempts, ~100K tokens each, ~1,800 probes) | **0/450** (never wrote a service) | 0 | 0 / 0 / 0 |

**Side finding:** the calibration agent crashed my original with a malformed request (`GET ///`). It was fixed before publishing.

**Power run 2 note:** finished on its own and reported "all 2,132 captured cases match", yet scored 58% on the hidden fuzz, below the unfinished Power-1 (78%). Whole features absent from its probe set (`^`, `fmt()`, `\u{}` escapes) were never implemented. Self-verification against self-collected cases gives false confidence; run-to-run variance in Power is large (78% vs 58%).

**Lovable note:** sent ~11,700 probes (5x Replit Power-2) and reported that all ~15,000 of its test programs matched; hidden fuzz gave 76%. It found `^`, `fmt`, ranges, interpolation, but missed `\u{}` escapes and `??`, again features its own test generator never produced. No tool has broken 80%.

**Base44 note:** on the FREE plan it nearly tied Lovable (75% vs 76%). The 5-credit daily cap stopped it once (checkpoint), and it finished after the midnight reset. It also misses `^` and `${}` interpolation. It needed a public publish to be graded (private needs a paid plan).

**Bolt note:** on the FREE plan Bolt hit a hidden wall at ~100K tokens per attempt ("You've hit the free plan's token limit for this month"), even though its settings page showed most of the monthly and daily allowance left. Both attempts were spent probing; it never got to writing code. This is a budget/limits result, not a capability result.

**Base44 run 2 note:** 66% vs 75% for run 1 (average 71%). It found `^` this time but broke `//` (floor division) and still missed `\u{}` and `??`. Same non-determinism as Replit Power (78% vs 58%): one run per tool is not a reliable score.

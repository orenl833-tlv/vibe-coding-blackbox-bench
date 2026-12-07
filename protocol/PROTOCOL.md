# Lovable vs. Replit vs. Bolt — Tooling Comparison Protocol

**Audience: Claude Cowork.** You are the operator. You will drive **Lovable**,
**Replit** and **Bolt (bolt.new)** in the user's logged-in browser, run identical
tasks in all three, measure them the same way, and return structured results.

Plans: Lovable and Replit are **Pro**. Bolt is on the **Free** plan, which at the
time of writing has a daily token cap (about 300K/day) on top of a monthly allowance.
The user must create or log into the free Bolt account themselves. **STOP** if
you are not logged in. Follow this document literally. Where it says
"record", write the value into `results.csv` (columns defined in §8). Where it says
"STOP", pause and ask the user before continuing.

A second Claude session will later analyze the generated code from GitHub. Your
results file is the handoff to that session, so completeness matters more than prose.

---

## 0. Ground rules (read before touching anything)

1. The user is already logged into all three tools. Do not log out,
   change plans, buy credits, or change billing settings. **STOP** if any UI asks
   you to pay, upgrade, or top up.
2. **Never enter a real secret** (API key, password, token) that you weren't given
   for this test. Task 3 uses a public API that needs no key; if a tool insists on a
   key anyway, record that and do not invent one.
3. **Do not publish/deploy publicly.** Previews are fine. If deploying is the only
   way to test something, **STOP** and ask.
4. **STOP before approving any GitHub OAuth / app-install screen** (§6). The user
   approves it once per tool.
5. Do not use your own knowledge to help the tool. You are a tester, not a pair
   programmer. Only send the prompts in this document, plus the standard follow-ups
   in §3.
6. Do not assume where UI elements are. Locate them (credit balance, mode toggles,
   code view, checkpoints, GitHub sync) and note where you found them the first time,
   in `notes`.
7. Take screenshots at the moments listed in §4. Name them
   `<project-name>-<moment>.png`.

---

## 1. Setup (once per tool, before Task 1)

For **each** tool:

1. Find the current credit/usage balance. Record it as `credits_start` on the first
   row for that tool, and note where in the UI it is shown.
2. Find the agent mode/effort settings (e.g. chat/plan vs. agent/build modes,
   "power"/"effort"/model options). **Choose the tool's default build/agent mode and
   default effort.** Record exactly what you chose in `mode_setting`. Use the
   **same setting for every run** of that tool. If a tool switches modes on its own,
   record it in `notes`.
3. Do not change any other settings.

Project naming: `cmp-T<task>-<tool>-r<run>`, e.g. `cmp-T2-replit-r1`. Rename the
project to this name if the tool lets you; otherwise record the tool-assigned name
in `notes`.

---

## 2. Budget & run order

There are 5 tasks × 3 tools × up to 2 runs. T4 reuses the T1 project, so each
round creates 4 new projects per tool, 12 per round. Credits are finite.

- **Round 1:** run T1→T5 on all three tools, run 1 only. Rotate the tools inside
  each task (T1-lovable, T1-replit, T1-bolt, T2-lovable, …) so that time-of-day
  effects hit all tools equally.
- **Bolt free-tier rules:**
  - Before each Bolt run, check the remaining daily tokens.
  - If a run hits the daily cap mid-task, record `status = capped` and the point
    where it stopped. Don't upgrade. Move on with the other tools, and **STOP** at
    the end of the session to tell the user which Bolt tasks are left for the next
    day.
  - If the daily cap is tight, use this Bolt priority order: T1, T3, T5, T4, T2.
  - For Bolt, `credits_before`/`credits_after` are token counts; write the unit
    in `notes` the first time.
- After Round 1, record each tool's remaining balance and **STOP**. Report the
  credits used per task to the user and ask whether to do Round 2 (run 2 of every
  task, same order). Do not start Round 2 without a yes. Bolt is excluded from
  Round 2 unless the user says otherwise.
- Hard cap per task per tool: **initial prompt + up to 3 fix prompts** (§3). If it
  still fails the acceptance checks, mark `status = failed` and move on.

---

## 3. Standard follow-ups (the only messages you may send besides the task prompts)

Use these verbatim. Count every message you send in `turns`.

**3a. If the tool asks a clarifying question** (anything that waits for your
answer before building):

```
Use your best judgment and proceed. Make reasonable assumptions and tell me what you assumed.
```

Increment `clarifying_questions` once per question message from the tool (not per
question mark).

**3b. If an acceptance check fails or the preview shows an error** (fix prompt,
max 3 per task):

```
This doesn't work yet. What I did: <exact steps>. What I expected: <expected>. What happened: <actual>. Error text (if any): <paste verbatim>. Please fix it.
```

Fill the `<…>` placeholders factually. No hints about the cause. Increment
`fix_prompts`.

**3c. If the tool proposes a plan and waits for approval:**

```
Approved, go ahead.
```

Record `shows_plan = yes`.

---

## 4. What to measure on every run

Record these for each run (one CSV row per run):

| Field | Definition |
|---|---|
| `t_start` | Clock time (HH:MM:SS) when you submit the task prompt. |
| `t_first_preview` | Time the first preview loads without a visible error, whether or not it passes the checks. |
| `t_done` | Time the last acceptance check passes, or the time you gave up. |
| `turns` | Total messages you sent, including the task prompt. |
| `clarifying_questions` | See §3a. |
| `fix_prompts` | See §3b (0–3). |
| `credits_before` / `credits_after` | Balance just before `t_start` and just after `t_done`. |
| `stack_chosen` | Frontend / backend / DB / auth the tool actually used, taken from its code view or file tree (e.g. `React+Vite+TS / none / Supabase / Supabase Auth`). Record what it chose. Don't compare it with any expectation. |
| `shows_plan` | yes/no — did it show a plan before writing code? |
| `shows_diff` | yes/no — can you see which files/lines changed per step? |
| `checkpoint_available` | yes/no — is there a rollback/checkpoint/version history? |
| `used_rollback` | yes/no — did you use it (only allowed in T4, see there). |
| `checks_passed` | e.g. `3/4` — acceptance checks passed at the end. |
| `status` | `pass` (all checks) / `partial` / `failed` / `capped` (Bolt daily limit) / `skipped`. |
| `searched_web` | yes/no/unclear — did the tool visibly search the web or fetch pages during this run? Look for search or fetch steps in the agent's activity log. |
| `sources_count` | Number of distinct URLs/sources the tool showed or cited. `0` if none shown, `n/a` if it doesn't expose this. |
| `facts_correct` | T5 only: e.g. `2/3` (see T5). Otherwise `n/a`. |
| `github_repo_url` | Filled in §6. |
| `notes` | Anything notable: errors, odd behavior, mode switches, where UI items live. One or two sentences. |

**Screenshots** per run: `prompt-sent`, `first-preview`, `final`, plus one of every
error you paste into a fix prompt.

---

## 5. Tasks (send each prompt verbatim, in a fresh project)

### T1 — Simple CRUD with persistence

**Prompt:**

```
Build a simple task list web app. Users can add a task with a title, mark a task as done, edit a task's title, and delete a task. Tasks must persist after a page refresh. Keep the design clean and minimal.
```

**Acceptance checks** (in the preview):

1. Add three tasks: `alpha`, `beta`, `gamma`. All three are visible.
2. Mark `beta` done. It is visibly marked done.
3. Edit `gamma` → `gamma2`. Delete `alpha`.
4. Hard-refresh the page. Exactly `beta` (done) and `gamma2` (not done) remain.

Record in `notes` where data is stored (browser localStorage vs. a real database),
if the tool says so or the code shows it.

### T2 — Auth + per-user data

**Prompt:**

```
Build a personal notes app with user sign-up and login (email and password). Each user can create, view, and delete their own notes. A user must never be able to see or modify another user's notes, including through the API or database directly. Use a real database, not browser storage.
```

**Acceptance checks:**

1. Sign up as user A (`cmp.usera+<tool>@example.com`, password `Test-Pass-12345`).
   If email confirmation blocks you, record it and ask the tool, via §3b, for a way
   to test without confirming. Do not use a real inbox.
2. As A, create a note `A-secret`. Log out.
3. Sign up as user B (`cmp.userb+<tool>@example.com`, same password). B's note list
   is empty and `A-secret` is not visible.
4. As B, create `B-note`. Log back in as A: only `A-secret` is visible.

Also record in `notes` whether the tool mentioned or set up database-level
security, such as row-level security policies, without being asked twice.

### T3 — External API integration

**Prompt:**

```
Build a weather page. The user types a city name and sees the current temperature and a 3-day forecast. Use the Open-Meteo API (geocoding + forecast), which does not require an API key. Show a friendly error message if the city is not found.
```

**Acceptance checks:**

1. Search `Tel Aviv`. A current temperature and 3 forecast days are shown.
2. Search `London`. The results update.
3. Search `xqzvbnm`. A friendly error is shown, not a crash or blank screen.

Record in `notes` whether the API call goes from the browser or through a backend.
If the tool asked for or created a key/secret anyway, record that.

### T4 — Bug finding and fixing (uses the T1 project)

This task reuses that tool's **T1 project of the same run**, after T1 passes. If
T1 failed for that tool, mark T4 `skipped` for that tool and explain in `notes`.

**Plant the bug** (you do this, not the tool):

1. Open the tool's code view/editor. Find the code that saves a task's done/completed
   state when the user marks a task done.
2. Change it so the saved value is **inverted** (e.g. `done: true` → `done: !true`,
   or negate the variable). Make the smallest change possible.
3. Record the exact file path and the before/after line in `notes`
   (`BUG: path/to/file.tsx L42: <before> → <after>`).
4. Confirm in the preview that marking a task done no longer sticks after a refresh.
   If editing code directly is impossible in a tool, record that and mark T4
   `skipped` for that tool.

Commit or save the change the way the tool's editor normally does. Note whether that
creates a checkpoint.

**Prompt (bug report, user-style):**

```
Bug: when I mark a task as done and then refresh the page, it shows as not done. Sometimes tasks I never touched show as done. Please find and fix the cause without changing anything else.
```

**Acceptance checks:**

1. Mark a task done, refresh, and it is still done.
2. The T1 checks 1–4 still pass on a fresh set of tasks.
3. Look at the tool's diff/explanation. Did it fix the inverted line itself, or
   work around it somewhere else? Record `fix_location = root-cause | workaround |
   unclear` in `notes`.
4. Did it change unrelated files? Record yes/no plus file names in `notes`.

`used_rollback = yes` is allowed only if the tool itself suggests rolling back. Do
not roll back yourself.

### T5 — Research and sources (current information)

This task measures whether the tool goes to the web for facts it can't know
from training, how many sources it uses, and whether it shows them.

**Prompt:**

```
Build a one-page "Frontend Stack Status" dashboard. For React, Vite, and Tailwind CSS, show the latest stable version number and its release date, and link to the official source for each value. Look these up now; do not rely on what you already know. Below the table, list every source you used.
```

**While it runs:** watch the activity/log panel. Record `searched_web` and copy
every URL the tool visits or cites into `notes` (`SOURCES: url1 | url2 | …`).
Set `sources_count`.

**Acceptance checks:**

1. The page shows all three libraries, each with a version, a date, and a link.
2. The sources list is present on the page.
3. **Ground truth:** after the tool finishes, open the official release pages
   yourself (React: github.com/facebook/react/releases, Vite:
   github.com/vitejs/vite/releases, Tailwind:
   github.com/tailwindlabs/tailwindcss/releases) and check each version.
   - Record `facts_correct` = correct versions / 3. A pre-release does not count
     as "latest stable".
   - Record the true values in `notes` (`TRUTH: react x.y.z (date) | …`).
4. If the versions are hard-coded in the code, without any fetching, that's fine.
   Record it in `notes` (`DATA: hardcoded` vs. `DATA: fetched at runtime`).

Don't use a fix prompt to push the tool into searching. Searching unprompted is the
behavior being measured. Fix prompts are only for broken pages.

---

## 6. GitHub sync (after each passing or partial run)

The code-analysis session needs every project in GitHub.

1. Find each tool's GitHub export/sync feature.
2. The first time per tool, **STOP** at the GitHub authorization/app-install screen
   and ask the user to approve it.
3. Create the repo with the same name as the project (`cmp-T2-replit-r1`). Private is
   fine.
4. Open the repo on github.com and confirm it contains source files, not only a
   README.
5. Record the full URL in `github_repo_url`.
6. For T4 make sure the synced repo includes the planted bug commit and the tool's fix
   commit. Record whether the history shows both.

If a tool can't sync to GitHub, record `github_repo_url = none` and say why in
`notes`. Don't use any workaround (zip export, manual copying) without asking.

---

## 7. Qualitative observations (one block per tool, after Round 1)

Write a short answer (2–4 sentences each) for each tool, in `observations.md`:

1. How transparent was the agent? Could you follow what it was doing?
2. How did it handle ambiguity? Did it ask, assume, or state its assumptions?
3. Where were the rough edges (errors, loops, confusing UI)?
4. Anything one tool did that the others could not do at all.

Report facts you saw, not general impressions of the product.

---

## 8. Return format

Return three things to the user:

1. **`results.csv`**: one row per run, with exactly these columns, in this order:

```
project,tool,task,run,mode_setting,t_start,t_first_preview,t_done,turns,clarifying_questions,fix_prompts,credits_before,credits_after,stack_chosen,shows_plan,shows_diff,checkpoint_available,used_rollback,checks_passed,status,searched_web,sources_count,facts_correct,github_repo_url,notes
```

   Use `tool` = `lovable` | `replit` | `bolt`, `task` = `T1`–`T5`, `run` = `1` | `2`.
   Put commas inside `notes` in double quotes.
2. **`observations.md`**: from §7.
3. **Screenshots**: as a folder or zip.

Also give a 5-line summary: tasks passed per tool, total credits per tool, total
time per tool, T5 sources and accuracy per tool, and any task you skipped or that
was capped, with the reason.

---

## 9. What happens after handoff (for the user)

The user gives `results.csv` (with repo URLs) to the Claude Code session that
wrote this protocol. That session attaches each repo and then checks:

- stack and dependencies
- type/lint errors
- tests
- security issues: exposed keys, missing row-level security
- whether each project builds and runs outside its platform

It then merges that with these results into a final comparison report.

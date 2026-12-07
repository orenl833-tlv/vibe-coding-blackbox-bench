# Round 2 addendum — "tuned settings" variant (approved by user 29 Nov 2026, 17:15)

Round 2 is **not** a repeat of Round 1 with defaults. Each tool runs the same 5 task prompts
with settings that approximate a "plan first, then build cheaply" workflow, within budget.
Everything in PROTOCOL.md still applies (prompts, acceptance checks, §3 follow-ups,
fix-prompt cap, STOP rules, measurements) except what is listed here.

| Tool | Setting for run 2 | Why |
|---|---|---|
| Replit | **Free mode** (Auto model). Do not switch to Power/Max. | Replit balance is $9.70 until the 13 Dec reset; Free mode has its own no-cost allowance. |
| Lovable | Send each task prompt in **Plan mode**; when the plan is ready, approve it with §3c ("Approved, go ahead.") so it builds in **Build mode**. | Closest Lovable equivalent to "advisor plans, worker builds" (no model picker exists). |
| Bolt | Tomorrow, after the Round 1 leftovers (T4, T2): **Plan toggle on + Standard agent** (free plan). | Free plan has Standard only; daily token cap applies. |

Order for run 2: T1, T3, T5, T4, T2 (T2 last because it was the most expensive in Round 1).

STOP rules added:
- Replit: if the Free allowance runs out or Replit offers/asks to switch to a paid mode, **STOP** and ask. Never switch mode on my own.
- Lovable: if a Plan-mode reply asks clarifying questions, answer with §3a.

Record `mode_setting` exactly as used (e.g. `Free / Auto`, `Plan -> Build`). Project names `cmp-T<task>-<tool>-r2`.

# vibe-coding-blackbox-bench

A hands-on comparison of vibe-coding tools (Lovable, Replit, Base44, with early runs on Bolt) on identical tasks. Each task got the same prompt and the same small set of allowed follow-up messages.

It started with ordinary app tasks: a task list, sign-in and access rules, an external API, a planted bug and web research. Every tool passed those, so the tests got harder, ending with **Clone-X**: a black-box rebuild inspired by [ProgramBench](https://arxiv.org/abs/2605.03546).

## Clone-X: rebuild an undocumented language from its behaviour

- **The original:** ShukScript is a small programming language invented for this test, so no model could have seen it in training. It runs as a live web service (`GET /api/run`), and its docs cover only about a third of the language.
- **The task:** one identical prompt asks each tool to build a replacement that returns exactly the same HTTP status and JSON for every program, without calling the original. The tools can probe the live service as much as they like.
- **Grading:** a hidden differential test of 450 generated programs in three tiers (single expressions, multi-line programs, edge cases and errors). Each program is sent to both the original and the rebuild, and the answers are compared.

| Tool | Score (semantic match, of 450) | Build time | Cost |
|---|---|---|---|
| Lovable | 76% | 22 min | ≈ $10.80 (36 credits) |
| Base44 (free plan), 2 runs | 75% and 66% (avg 71%) | ≈ 28 min per run | $0 (free plan; run 1 used ≈ 9 of 25 monthly credits) |
| Replit Power, 2 runs | 78% and 58% (avg 68%) | ≈ 18 min per run | ≈ $3.00 per run |
| Replit free mode | 15% | ≈ 6 min | $0 |
| Bolt (free plan) | not graded: hit a token limit before writing a service | — | $0 |

What came out of it:
- **Every tool reported that everything worked.** They all checked their rebuild against thousands of programs they had written themselves, and all of those matched. The hidden test exposed the features they never thought to probe.
- **Runs aren't repeatable.** The same tool with the same prompt scored 78% and 58% (Replit Power), and 75% and 66% (Base44).

![Clone-X results](linkedin/chart_clonex_results.png)

## What's here

| Folder | Contents |
|---|---|
| `protocol/` | The test protocol, later round additions, the Clone-X runbook and a static analysis of open-lovable and bolt.diy |
| `results/` | `results.csv` (all runs; built by `build_csv.py`), `observations.md`, the full operator log, and the blind-scoring pack and key |
| `prompts/` | The exact prompts for the harder rounds |
| `materials/` | Repos and fixtures used by Round 6 tasks |
| `linkedin/` | The post, charts and the scripts that make them |
| `screenshots/` | Screenshots from the earlier rounds |

## Not included

The ShukScript source, the hidden grader and its access token are kept out of this repo on purpose. The reference service is still live, and publishing them would let anyone pass the test without doing the work. The reference for the earlier CLONE task is left out for the same reason.

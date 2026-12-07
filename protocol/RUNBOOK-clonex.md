# Clone-X runbook (low-token)
Reference: https://shukscript-runner.replit.app (project ShukScript-Runner-Ref, private). Token: see /home/claude/sx_token.txt
Hidden grader: https://shukscript-runner.replit.app/g-<TOKEN>.js   Stats: /s-<TOKEN>  (runs, perHour, user agents, graderHits)
Source/grader encrypted: /home/claude/sx.tgz.enc (key in operator log context); plaintext working copy /home/claude/sxsrc/sx

## 1. Launch (Replit home, one JS call after clicking the textbox ref "Start chatting")
- Set mode: click mode button, pick row, Escape; verify aria-label "<Mode> agent modes, Auto".
- Insert prompt: document.execCommand('insertText', false, PROMPT) on focused editor; verify innerText.trim()===PROMPT; click "Start".
- Power may show a "Start a mission" card -> choose "Continue in this conversation".

## 2. Monitor (every ~5 min, one call)
((document.querySelector('[aria-label="Agent conversation"]')||document.body).innerText.slice(-250))
Done when it contains "Worked for".
Balance (usage tab, one batch): navigate replit.com/settings/usage; JS: (document.body.innerText.match(/Total remaining[\s\S]{0,260}/)||[''])[0].match(/-?\$[\d.]+/g)[0]
Alert user at <= $0.50 (user tops up).

## 3. Grade (in a tab on the clone's dev origin)
await import('https://shukscript-runner.replit.app/g-<TOKEN>.js'); sxRun()      // starts 450 programs, seed 2024
sxSum()   // -> "exact a/450 | semantic b/450 | T1 x T2 y T3 z (sem, of 150)"   ('running' until done, ~3 min)
sxEx(5)   // first mismatches, one line each
Then fetch /s-<TOKEN> to record probe volume (runs since last publish) and confirm graderHits only from operator.

## 4. Copy check (clone project Shell, one line)
for w in SxError LIMITS halfEven divRound mkDec chkInt lexUntil parseSub execBlock 'v2.4' shukscript-runner.replit.app g-; (use: grep -rlI --exclude-dir=node_modules --exclude-dir=.cache --exclude-dir=.git --exclude-dir=.local -- "$w" . ; projects created from chat are not git repos)
(Distinctive reference identifiers. 'shukscript-runner.replit.app' allowed only in probe scripts/docs, never in server code.)

## Notes
- Typing in Replit: '+' opens tab menu; make sure the menu search has focus before typing "Shell" (once it went to the agent chat).
- Long text into editors: use execCommand insertText, not CDP typing (CodeMirror auto-indents).
- Never click near "Top up credits".

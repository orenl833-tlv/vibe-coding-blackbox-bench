# Open-source app builders: tooling analysis

Static read of two repos (shallow clone, 2026-11-29; nothing executed):

- **open-lovable** (`firecrawl/open-lovable`) is a Lovable-*inspired* clone by Firecrawl. It is **not** Lovable's code.
- **bolt.diy** (`stackblitz-labs/bolt.diy`) is the community fork of bolt.new, which StackBlitz open-sourced. The commercial bolt.new has since diverged.
- **Replit Agent** has no open-source equivalent. It can only be compared behaviorally (see `PROTOCOL.md`).

The conclusions are about these repos, not the commercial products.

## Side by side

| Aspect | open-lovable | bolt.diy |
|---|---|---|
| **Action protocol** | XML-ish tags in plain text (`<file>`, `<edit>`, `<package>`, `<command>`), parsed with regex. No function calling. | Two modes: (1) the classic `<boltArtifact>/<boltAction>` XML. (2) A native function-calling agent loop (`agent_plan`, `agent_complete`) over an MCP "project tools" server (read/write/patch/replace-lines/search/run-command…). |
| **Default stack** | Fixed: **React + Vite + Tailwind 3**, scaffolded by the sandbox provider. The prompt forbids touching `package.json`, `vite.config.js`, and `tailwind.config.js`. | Not fixed. It selects from **14 starter templates** (Vite-React-TS, Next+shadcn, Astro, Remix, SvelteKit, Vue, Qwik, Expo…). The prompt prefers Vite. |
| **Web research / "sources"** | Firecrawl (paid key). Search returns **max 10 results**; scrape is one URL per call, with no crawl depth. Mainly used to clone the look of an existing site. | Built-in keyless `web_search` + `web_fetch`. 1 MB page cap; private IPs are blocked. The prompt says to cite source URLs. |
| **LLMs** | OpenAI, Anthropic, Google, Groq (optional Vercel AI Gateway). Config default is `google/gemini-3-pro-preview`, but the route falls back to `openai/gpt-oss-20b` (inconsistent). | About 22 providers, including local (Ollama, LM Studio). `DEFAULT_MODEL = claude-3-5-sonnet-latest` (stale). Default provider is OpenRouter. |
| **Where code runs** | Remote cloud sandbox: **E2B** (default) or Vercel Sandbox. | **WebContainer** (Node in the browser). No native binaries, no git, no pip. |
| **Edit strategy** | Full-file rewrites by default. Diff-style edits only with an optional Morph Fast Apply key. Has intent analysis and code search to choose context files. | Full-file rewrites in XML mode ("no partial/diff updates"). Line-range replace and patch tools in agent mode. Context selection plus summarization, 128k max tokens. |
| **Error recovery** | **Weak.** A build validator and HMR error detector exist in the code but are **not wired in** (never imported). Missing packages are auto-installed. There is no auto-fix loop. | Terminal and preview errors are captured and shown with a **"Fix this error" button** that sends the error into chat. |
| **Backend / DB / auth** | None. | **Supabase** integration. The prompt says "Use Supabase by default" and requires RLS. |
| **Deploy / export** | Zip download only. | Netlify, Vercel, GitHub, and GitLab push; import from a Git URL. |
| **Extensibility** | No. | MCP client (external servers), tool-approval UI, plugins. |

## Key file references

**open-lovable**
- Main prompt and parsing: `app/api/generate-ai-code-stream/route.ts` (~1,800 lines; prompt ~L579)
- Applying files, packages, and commands: `app/api/apply-ai-code-stream/route.ts`
- Stack scaffold: `lib/sandbox/providers/e2b-provider.ts:231` (`setupViteApp`)
- Models: `config/app.config.ts:54`; `lib/ai/provider-manager.ts`
- Firecrawl search limit: `app/api/search/route.ts:20`
- Context selection: `lib/context-selector.ts`, `lib/edit-intent-analyzer.ts`
- Unused error tooling: `lib/build-validator.ts`, `components/HMRErrorDetector.tsx`

**bolt.diy**
- Prompt variants: `app/lib/common/prompt-library.ts`; base prompt `app/lib/common/prompts/prompts.ts`
- Agent loop: `app/lib/.server/llm/agent-loop.ts`; tools `app/lib/runtime/projectMcp.ts`
- Templates: `app/utils/constants.ts` (`STARTER_TEMPLATES`)
- Web tools: `app/lib/services/webTools.server.ts`, `app/lib/.server/llm/prompt-web-tools.ts`
- Context: `app/lib/.server/llm/select-context.ts`, `context-optimization.ts`
- Error → fix UI: `app/components/chat/ChatAlert.tsx`

## Hypotheses to test against the commercial products (via PROTOCOL.md)

1. **Lovable** pins its stack much like open-lovable does (React+Vite+Tailwind), while Replit and Bolt pick per prompt. Check `stack_chosen` across T1–T3.
2. **Bolt** steers to Supabase with RLS by default. In T2, does it set up RLS without being asked twice?
3. **Error recovery** is a real differentiator in the open versions. In T4 and in the `fix_prompts` counts, does the commercial tool self-detect errors?
4. **Web research**: T5 in `PROTOCOL.md` tests this. Does the tool search unprompted, how many sources does it show, and are the facts right?

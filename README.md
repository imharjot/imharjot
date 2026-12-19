## Harjot Singh

Full-stack engineer, backend at heart. I build systems that stay correct and fast when a lot of people hit them at the same moment.

Over the past few years, I’ve worked on backend and distributed systems—rewriting services, rethinking architectures, improving data pipelines, and making deployments more reliable. Most of that work is private, so the projects below show how I approach performance, concurrency, operations, and system design in practice.

## Selected work

- **[deployment-console](https://github.com/imharjot/deployment-console)** — a self-hosted console for teams on Amazon ECS. It reads environments, services, databases, and the connections between them straight from AWS, then adds logs, metrics, CI, guarded deploys and rollbacks, roles, an audit log, and an approval-gated API for AI agents. Next.js and TypeScript, 1,500+ tests, and a simulated AWS account so you can try it without one.
- **[lockd](https://github.com/imharjot/lockd)** — a reservation engine for unique inventory, written in Go. TTL leases, fencing tokens, fair per-key queueing, WAL recovery, and a linearizability-checked core.
- **[oversell](https://github.com/imharjot/oversell)** — a correctness fuzzer that races concurrent requests at a checkout and tells you, deterministically, whether it oversells — then hands back a replayable repro.
- **[DropHouse](https://github.com/imharjot/drophouse)** — a real-time timed-drop auction: a no-oversell bid core, a server-authoritative anti-snipe clock, and an append-only ledger you can replay.

## Open source

My recent contributions focus on correctness fixes in backend libraries and AI tooling: serialization, validation, types, and the edge cases around them.

### Merged contributions

<!-- OSS:MERGED:START -->

- **go-gitea/gitea** — [fix\(admin\): list bot accounts' emails in the admin email list](https://github.com/go-gitea/gitea/pull/40843).
- **plotly/plotly.js** — [Keep \`\_template\` out of the rangeslider y-axis in layout](https://github.com/plotly/plotly.js/pull/8234).
- **nushell/nushell** — [fix\(parser\): reject closure parameters on a \`def\` body](https://github.com/nushell/nushell/pull/19898).
- **atuinsh/atuin** — [fix: keep resume clipboard alive on X11](https://github.com/atuinsh/atuin/pull/4836).
- **hivecommons/hive** — [🐛 fix: classify completed headless Claude kicks](https://github.com/hivecommons/hive/pull/20433).
- **johnkerl/miller** — [fix\(strptime\): reject dangling trailing percent](https://github.com/johnkerl/miller/pull/2338).
- **charmbracelet/bubbletea** — [fix: preserve exact-width lines printed above the view](https://github.com/charmbracelet/bubbletea/pull/1888).
- **pingdotgg/t3code** — [fix\(shared\): ignore unfinished quoted Git config continuations](https://github.com/pingdotgg/t3code/pull/30743).
- **pingdotgg/t3code** — [fix\(server\): read continued core.bare values during onboarding](https://github.com/pingdotgg/t3code/pull/30174).
- **bombshell-dev/clack** — [fix: respect the prompt output stream width](https://github.com/bombshell-dev/clack/pull/630).
- **bombshell-dev/clack** — [fix\(prompts\): render falsy options in limitOptions](https://github.com/bombshell-dev/clack/pull/628).
- **mikefarah/yq** — [fix\(yaml\): preserve line numbers after header preprocessing](https://github.com/mikefarah/yq/pull/2939).
- **Fastify multipart** — [Multipart onFile types](https://github.com/fastify/fastify-multipart/pull/624).
- **GPT Researcher** — [Preserve loaded MCP settings](https://github.com/assafelovic/gpt-researcher/pull/2193).
- **MCO** — [Treat Ollama model names as positional probe arguments](https://github.com/mco-org/mco/pull/129).
- **Astro** — [Preserve empty request cookie values](https://github.com/withastro/astro/pull/18226).
- **Inquirer** — [Prevent submissions while a search prompt is loading](https://github.com/SBoudrias/Inquirer.js/pull/2291).
- **MCO** — [Probe the requested Ollama model directly](https://github.com/mco-org/mco/pull/128).
- **Fastify caching** — [Prevent caching non-success responses](https://github.com/fastify/fastify-caching/pull/192).
- **Fastify Postgres** — [PostgreSQL client constructor types](https://github.com/fastify/fastify-postgres/pull/219).
- **Medusa** — [Invalidate list caches when entities change](https://github.com/medusajs/medusa/pull/15747).
- **K9s** — [Clarify field-selector constraints for resource jumps](https://github.com/derailed/k9s/pull/4062).

<!-- OSS:MERGED:END -->

### Incorporated upstream

My [Instructor batch-validation fix](https://github.com/567-labs/instructor/pull/2743) was incorporated through [#2767](https://github.com/567-labs/instructor/pull/2767), with credit in the changelog. The original PR was closed without merging, so it is separate from the merged list above.

### Pending contributions

These PRs are still open. Some are awaiting review or approval for CI to run.

<!-- OSS:PENDING:START -->

<details>
<summary>View the open pull requests</summary>

| Project | Contribution |
| --- | --- |
| Axios | [Preserve nested Buffer paths in URL-encoded forms](https://github.com/axios/axios/pull/11290) |
| BerriAI/litellm | [fix\(langfuse\_otel\): include default tags in OTel v2](https://github.com/BerriAI/litellm/pull/49858) |
| biomejs/biome | [fix\(noUselessElse\): withhold the fix when else declarations would collide with the enclosing scope](https://github.com/biomejs/biome/pull/13755) |
| browserslist/browserslist | [Show error instead of stack trace for unknown coverage region in CLI](https://github.com/browserslist/browserslist/pull/981) |
| Chainlit | [Apply negative-feedback filters in SQLAlchemy](https://github.com/Chainlit/chainlit/pull/3069) |
| Crush | [Preserve UTF-8 when truncating fetched content](https://github.com/charmbracelet/crush/pull/4025) |
| dagger/dagger | [filesync: ignore umask write bits in stat hashes](https://github.com/dagger/dagger/pull/15308) |
| dask/dask | [\[unsupervised AI\] Memoize Expr.\_substitute results to avoid exponential fused optimize](https://github.com/dask/dask/pull/12821) |
| denoland/deno | [fix\(core\): unlock ArenaSharedAtomic after failed allocation](https://github.com/denoland/deno/pull/37247) |
| Drizzle | [Preserve stack traces for unknown CLI errors](https://github.com/drizzle-team/drizzle-orm/pull/5910) |
| fastify/light-my-request | [fix: split a string payload by bytes, not by UTF-16 code unit](https://github.com/fastify/light-my-request/pull/429) |
| get-value | [Point package types to the built declarations](https://github.com/jonschlinkert/get-value/pull/38) |
| highlightjs/highlight.js | [fix\(csharp\) keep method highlighting for nested generic and tuple return types](https://github.com/highlightjs/highlight.js/pull/4621) |
| ipfs/kubo | [fix\(autotls\): apply Addresses.NoAnnounce to AutoTLS short addresses](https://github.com/ipfs/kubo/pull/11511) |
| LangChain.js | [Keep scalar OpenAI response metadata consistent across chunks](https://github.com/langchain-ai/langchainjs/pull/11084) |
| LangChain.js | [Handle Anthropic web-fetch results in streaming and serialization](https://github.com/langchain-ai/langchainjs/pull/11064) |
| LlamaIndex | [Handle empty keyword-table node IDs](https://github.com/run-llama/llama_index/pull/23360) |
| mobile-dev-inc/Maestro | [fix\(web\): retry reading the window size instead of crashing on a null](https://github.com/mobile-dev-inc/Maestro/pull/3847) |
| NousResearch/hermes-agent | [fix\(tools\): treat macOS "Operation not permitted" as a skipped path in search\_files](https://github.com/NousResearch/hermes-agent/pull/169432) |
| pdm-project/pdm | [fix\(export\): strip extras with --no-extras when exporting from pyproject.toml](https://github.com/pdm-project/pdm/pull/4079) |
| Pino | [Declare optional lastId on multistream results](https://github.com/pinojs/pino/pull/2454) |
| Pino serializers | [Serialize both branches of SuppressedError](https://github.com/pinojs/pino-std-serializers/pull/207) |
| pmndrs/react-spring | [fix: apply the final frame to the DOM before onRest](https://github.com/pmndrs/react-spring/pull/2707) |
| postcss/autoprefixer | [Do not throw on empty flex and transition values](https://github.com/postcss/autoprefixer/pull/1605) |
| postcss/postcss | [Accept arrays of props objects and strings in append\(\), prepend\(\) and friends](https://github.com/postcss/postcss/pull/2236) |
| prettier/prettier | [Fix HTML indentation in markdown task list items](https://github.com/prettier/prettier/pull/20659) |
| puckeditor/puck | [fix: keep children of &lt;Puck&gt; mounted when the preview mounts](https://github.com/puckeditor/puck/pull/1970) |
| quickwit-oss/quickwit | [fix: clarify aggregation shape in Swagger schema](https://github.com/quickwit-oss/quickwit/pull/7067) |
| rollup/plugins | [fix\(pluginutils\): keep a \_\_proto\_\_ key as an own property in dataToEsm](https://github.com/rollup/plugins/pull/2086) |
| sqlc-dev/sqlc | [compiler: register CTEs declared inside subqueries and other CTEs](https://github.com/sqlc-dev/sqlc/pull/4749) |
| sqlc-dev/sqlc | [catalog: skip LIKE columns already added by INHERITS](https://github.com/sqlc-dev/sqlc/pull/4748) |
| sqlc-dev/sqlc | [codegen/golang: map sized SQLite types like CHAR\(255\) and BOOLEAN\(2\)](https://github.com/sqlc-dev/sqlc/pull/4727) |
| sqlc-dev/sqlc | [compiler: resolve schema-qualified column refs in GROUP BY and ORDER BY](https://github.com/sqlc-dev/sqlc/pull/4726) |
| sveltejs/svelte | [fix: don't count async work of an uncommitted fork in \`$effect.pending\(\)\`](https://github.com/sveltejs/svelte/pull/19703) |
| textgen | [Fix prefix collisions in bare tool-call names](https://github.com/oobabooga/textgen/pull/7667) |
| traefik/traefik | [Apply more\_\* header directives before add\_header](https://github.com/traefik/traefik/pull/14428) |
| traefik/traefik | [Trim quotes from add\_header header name](https://github.com/traefik/traefik/pull/14427) |
| tsenart/vegeta | [attack: make -rate=infinity mean an unlimited rate](https://github.com/tsenart/vegeta/pull/773) |
| typeorm/typeorm | [fix\(query-builder\): match quoted select alias when ordering paginated joins](https://github.com/typeorm/typeorm/pull/13141) |
| wezterm/wezterm | [mux: measure get-pane-direction from the given pane, not the active one](https://github.com/wezterm/wezterm/pull/8478) |

</details>

<!-- OSS:PENDING:END -->

<!-- OSS:COUNTS:START -->

*22 merged OSS PRs · 40 open. Lists refresh hourly from GitHub; personal project PRs are excluded.*

<!-- OSS:COUNTS:END -->

## Tools I reach for

- **Backend** — Go, Node.js, Fastify, TypeScript, PostgreSQL, Redis
- **Frontend** — React, Next.js, TypeScript
- **Cloud and ops** — AWS (ECS, RDS, CloudWatch), Docker, GitHub Actions
- **Also** — Java/Spring Boot, Medusa

Currently going deeper on Go and distributed-systems fundamentals.

---

## Contact

- Email — harjotsrance@gmail.com
- LinkedIn — https://www.linkedin.com/in/imharjot
- Website — https://harjotsingh.dev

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

- **psf/black** — [Don't add trailing whitespace to empty type comments](https://github.com/psf/black/pull/5911).
- **ianstormtaylor/slate** — [Keep a 0 child in slate-hyperscript](https://github.com/ianstormtaylor/slate/pull/6449).
- **briannesbitt/Carbon** — [Fix locale formats printing the weekday instead of the day of the month](https://github.com/briannesbitt/Carbon/pull/3428).
- **temporalio/sdk-go** — [Return an error instead of panicking when decoding binary payloads into a non-empty interface](https://github.com/temporalio/sdk-go/pull/3026).
- **vimeo/psalm** — [fix\(array\_slice\): renumber the int keys of an array that has string keys too](https://github.com/vimeo/psalm/pull/17824).
- **Inquirer** — [fix\(@inquirer/core\): keep typed trailing spaces on the prompt line](https://github.com/SBoudrias/Inquirer.js/pull/2566).
- **bombshell-dev/clack** — [fix\(core\): keep astral characters whole under the text and autocomplete cursor](https://github.com/bombshell-dev/clack/pull/669).
- **pipecat-ai/pipecat-client-web** — [fix\(client-js\): reject makeRequest when the request can't be built](https://github.com/pipecat-ai/pipecat-client-web/pull/319).
- **nats-io/nats.go** — [\[FIXED\] Expand the seed file path in UserCredentials](https://github.com/nats-io/nats.go/pull/2329).
- **johnkerl/miller** — [Overflow to float for \`MinInt64 + MinInt64\` and \`0 - MinInt64\`](https://github.com/johnkerl/miller/pull/2453).
- **orval-labs/orval** — [fix\(fetch\): serialize bigint query values in the shared runtime](https://github.com/orval-labs/orval/pull/4809).
- **thephpleague/commonmark** — [End a table at a line with only an HTML tag](https://github.com/thephpleague/commonmark/pull/1232).
- **twigphp/Twig** — [Fix the Elvis operator reading attributes twice](https://github.com/twigphp/Twig/pull/5109).
- **securego/gosec** — [fix\(G104\): match each call to its own operand in multi-value assignments](https://github.com/securego/gosec/pull/1898).
- **securego/gosec** — [fix\(G107\): check where the URL variable is declared, not its name](https://github.com/securego/gosec/pull/1899).
- **solidjs/solid** — [fix\(html\): namespace static xlink: and xml: attributes on SVG elements](https://github.com/solidjs/solid/pull/5498).
- **zauberzeug/nicegui** — [Fix from\_pandas for categorical columns of intervals and dates](https://github.com/zauberzeug/nicegui/pull/6635).
- **postcss/autoprefixer** — [Do not add -moz- break properties for KaiOS](https://github.com/postcss/autoprefixer/pull/1607).
- **urwid/urwid** — [Fix Edit with a bytes caption and a mask raising TypeError](https://github.com/urwid/urwid/pull/1927).
- **windmill-labs/windmill** — [fix\(cli\): keep colons in HEADERS env var values](https://github.com/windmill-labs/windmill/pull/13345).
- **grpc-ecosystem/grpc-gateway** — [fix\(openapiv3-merge\): reject duplicate operationIds across inputs](https://github.com/grpc-ecosystem/grpc-gateway/pull/7884).
- **python-pillow/Pillow** — [Keep the sample bit depth when reading uncompressed planar TIFFs](https://github.com/python-pillow/Pillow/pull/10943).
- **browserslist/browserslist** — [Resolve shareable stats from the path option like extends](https://github.com/browserslist/browserslist/pull/983).
- **alecthomas/chroma** — [fix\(lexers\): stop flagging blank lines in Bash Session output as errors](https://github.com/alecthomas/chroma/pull/1712).
- **browserslist/browserslist** — [Show error instead of stack trace for unknown coverage region in CLI](https://github.com/browserslist/browserslist/pull/981).
- **postcss/autoprefixer** — [Do not throw on empty flex and transition values](https://github.com/postcss/autoprefixer/pull/1605).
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
| air-verse/air | [fix: send the client IP without its port in X-Forwarded-For](https://github.com/air-verse/air/pull/985) |
| antonmedv/fx | [Expand character references in XML entity values](https://github.com/antonmedv/fx/pull/482) |
| apexcharts/apexcharts.js | [fix\(datetime\): truncate the ff and f fraction-of-second tokens](https://github.com/apexcharts/apexcharts.js/pull/5490) |
| Arize-ai/openinference | [fix\(mistralai\): record tool call arguments given as a JSON object](https://github.com/Arize-ai/openinference/pull/4829) |
| Axios | [Preserve nested Buffer paths in URL-encoded forms](https://github.com/axios/axios/pull/11290) |
| BerriAI/litellm | [fix\(langfuse\_otel\): include default tags in OTel v2](https://github.com/BerriAI/litellm/pull/49858) |
| biomejs/biome | [fix\(noUselessElse\): withhold the fix when else declarations would collide with the enclosing scope](https://github.com/biomejs/biome/pull/13755) |
| Chainlit | [Apply negative-feedback filters in SQLAlchemy](https://github.com/Chainlit/chainlit/pull/3069) |
| charmbracelet/bubbletea | [fix: align Every with the local clock, not UTC](https://github.com/charmbracelet/bubbletea/pull/1953) |
| cloudevents/sdk-go | [fix\(event\): return an error for an unparseable dataschema or schemaurl](https://github.com/cloudevents/sdk-go/pull/1413) |
| Crush | [Preserve UTF-8 when truncating fetched content](https://github.com/charmbracelet/crush/pull/4025) |
| dagger/dagger | [filesync: ignore umask write bits in stat hashes](https://github.com/dagger/dagger/pull/15308) |
| dask/dask | [\[unsupervised AI\] Memoize Expr.\_substitute results to avoid exponential fused optimize](https://github.com/dask/dask/pull/12821) |
| denoland/deno | [fix\(core\): unlock ArenaSharedAtomic after failed allocation](https://github.com/denoland/deno/pull/37247) |
| django-oauth/django-oauth-toolkit | [fix\(validators\): match the Basic authentication scheme case-insensitively](https://github.com/django-oauth/django-oauth-toolkit/pull/2008) |
| Drizzle | [Preserve stack traces for unknown CLI errors](https://github.com/drizzle-team/drizzle-orm/pull/5910) |
| dromara/carbon | [fix\(lang\): use the dative after "vor" and "in" in German](https://github.com/dromara/carbon/pull/437) |
| eternnoir/pyTelegramBotAPI | [Store the state name in StatePickleStorage.set\_state](https://github.com/eternnoir/pyTelegramBotAPI/pull/2669) |
| fastify/light-my-request | [fix: split a string payload by bytes, not by UTF-16 code unit](https://github.com/fastify/light-my-request/pull/429) |
| fern-api/fern | [fix\(cli\): keep inline OpenAPI types from replacing a same-named component schema](https://github.com/fern-api/fern/pull/19007) |
| get-value | [Point package types to the built declarations](https://github.com/jonschlinkert/get-value/pull/38) |
| getlago/lago-go-client | [fix: keep default base URL valid when SetUseIngestService\(false\) is called](https://github.com/getlago/lago-go-client/pull/389) |
| getlago/lago-ruby-client | [fix: keep the api\_url path prefix on endpoints outside the resource path](https://github.com/getlago/lago-ruby-client/pull/404) |
| getsentry/sentry-php | [fix\(dsn\): Reject DSNs without a project ID](https://github.com/getsentry/sentry-php/pull/2533) |
| getsentry/sentry-ruby | [fix\(baggage\): follow W3C percent-encoding and member syntax](https://github.com/getsentry/sentry-ruby/pull/3288) |
| gitpython-developers/GitPython | [fix\(refs\): ignore \`log.showSignature\` when reading reflogs](https://github.com/gitpython-developers/GitPython/pull/2391) |
| google/go-github | [fix!: Use cursor pagination for custom patterns](https://github.com/google/go-github/pull/4816) |
| goreleaser/goreleaser | [fix\(github\): take changelog author name and email from the commit](https://github.com/goreleaser/goreleaser/pull/7432) |
| highlightjs/highlight.js | [fix\(csharp\) keep method highlighting for nested generic and tuple return types](https://github.com/highlightjs/highlight.js/pull/4621) |
| Infisical/infisical | [fix\(secret-sync\): keep quoted values intact in Laravel Forge env file sync](https://github.com/Infisical/infisical/pull/10735) |
| ipfs/kubo | [fix\(autotls\): apply Addresses.NoAnnounce to AutoTLS short addresses](https://github.com/ipfs/kubo/pull/11511) |
| kevin1024/vcrpy | [Keep the brackets of IPv6 hosts in recorded request URIs](https://github.com/kevin1024/vcrpy/pull/1145) |
| koajs/koa | [fix\(context\): do not crash when inspecting app.context](https://github.com/koajs/koa/pull/2130) |
| LangChain.js | [Keep scalar OpenAI response metadata consistent across chunks](https://github.com/langchain-ai/langchainjs/pull/11084) |
| LangChain.js | [Handle Anthropic web-fetch results in streaming and serialization](https://github.com/langchain-ai/langchainjs/pull/11064) |
| langwatch/langwatch | [fix\(python-sdk\): end the LLM span when an async OpenAI request fails](https://github.com/langwatch/langwatch/pull/10763) |
| LlamaIndex | [Handle empty keyword-table node IDs](https://github.com/run-llama/llama_index/pull/23360) |
| MCO | [fix\(codex\): report unfinished turns as failed](https://github.com/mco-org/mco/pull/137) |
| microsoft/TypeChat | [fix\(zod\): emit native enum values without reverse mappings](https://github.com/microsoft/TypeChat/pull/577) |
| mikefarah/yq | [Keep XML text when +content is a sequence](https://github.com/mikefarah/yq/pull/3056) |
| minio/minio-go | [fix: reset the trailing checksum when a request is retried](https://github.com/minio/minio-go/pull/2386) |
| mobile-dev-inc/Maestro | [fix\(web\): retry reading the window size instead of crashing on a null](https://github.com/mobile-dev-inc/Maestro/pull/3847) |
| mobxjs/mobx | [fix\(eslint-plugin-mobx\): match quoted and computed literal keys in exhaustive-make-observable](https://github.com/mobxjs/mobx/pull/4812) |
| mobxjs/mobx-state-tree | [fix: check the refinement predicate when validating instances](https://github.com/mobxjs/mobx-state-tree/pull/2333) |
| NousResearch/hermes-agent | [fix\(tools\): treat macOS "Operation not permitted" as a skipped path in search\_files](https://github.com/NousResearch/hermes-agent/pull/169432) |
| onyx-dot-app/onyx | [fix\(file-processing\): read the whole ONYX\_METADATA JSON when a value contains a brace](https://github.com/onyx-dot-app/onyx/pull/20067) |
| open-cli-tools/concurrently | [fix: fall back to the default color for invalid rgb\(\) and ansi256\(\) arguments](https://github.com/open-cli-tools/concurrently/pull/704) |
| PHPMailer/PHPMailer | [Report the server's reply when it refuses the SMTP connection](https://github.com/PHPMailer/PHPMailer/pull/3432) |
| PHPOffice/PhpSpreadsheet | [SLOPE, INTERCEPT, FORECAST, STEYX, CORREL, RSQ, COVAR: don't throw when all x or y values are equal](https://github.com/PHPOffice/PhpSpreadsheet/pull/5258) |
| Pino | [Declare optional lastId on multistream results](https://github.com/pinojs/pino/pull/2454) |
| Pino serializers | [Serialize both branches of SuppressedError](https://github.com/pinojs/pino-std-serializers/pull/207) |
| pmndrs/react-spring | [fix: apply the final frame to the DOM before onRest](https://github.com/pmndrs/react-spring/pull/2707) |
| postcss/postcss | [Remove props and string arrays from NewChild type](https://github.com/postcss/postcss/pull/2236) |
| PostHog/posthog-android | [fix\(server\): clamp relative flag dates per month step and reject non-ASCII wildcard digits](https://github.com/PostHog/posthog-android/pull/1088) |
| PostHog/posthog-go | [fix\(flags\): don't read Go-only number spellings as numbers in local comparisons](https://github.com/PostHog/posthog-go/pull/545) |
| PostHog/posthog-python | [fix\(flags\): reject non-ASCII digits in semver values](https://github.com/PostHog/posthog-python/pull/1414) |
| PostHog/posthog-ruby | [fix\(flags\): treat a semver that starts with - or + as invalid instead of raising NoMethodError](https://github.com/PostHog/posthog-ruby/pull/455) |
| prettier/prettier | [Fix HTML indentation in markdown task list items](https://github.com/prettier/prettier/pull/20659) |
| puckeditor/puck | [fix: keep children of &lt;Puck&gt; mounted when the preview mounts](https://github.com/puckeditor/puck/pull/1970) |
| PyCQA/isort | [Keep a noqa parenthesized import whole when floating imports to top](https://github.com/PyCQA/isort/pull/2887) |
| Pylons/pyramid | [Skip empty sequence values in urlencode without a stray separator](https://github.com/Pylons/pyramid/pull/3890) |
| pypa/pipx | [🐛 fix\(script\): accept a single script in inject and run --spec](https://github.com/pypa/pipx/pull/2802) |
| python-telegram-bot/python-telegram-bot | [Don't escape text inside entities in Markdown V1 output](https://github.com/python-telegram-bot/python-telegram-bot/pull/5464) |
| python/typeshed | [\[croniter\] Accept str hash\_id in expand and is\_valid](https://github.com/python/typeshed/pull/17271) |
| quickwit-oss/quickwit | [fix: clarify aggregation shape in Swagger schema](https://github.com/quickwit-oss/quickwit/pull/7067) |
| react-hook-form/resolvers | [fix: keep nested field errors when an object-level error follows them](https://github.com/react-hook-form/resolvers/pull/931) |
| recharts/recharts | [fix\(Label\): size labels of negative bars with the absolute bar size](https://github.com/recharts/recharts/pull/8661) |
| rollup/plugins | [fix\(pluginutils\): keep a \_\_proto\_\_ key as an own property in dataToEsm](https://github.com/rollup/plugins/pull/2086) |
| Seldaek/monolog | [Fix RedactingFormatter missing secrets HtmlFormatter json-encodes and then html-escapes](https://github.com/Seldaek/monolog/pull/2151) |
| slack-go/slack | [fix\(socketmode\): keep the request on undecodable payloads](https://github.com/slack-go/slack/pull/1796) |
| sqlc-dev/sqlc | [compiler: register CTEs declared inside subqueries and other CTEs](https://github.com/sqlc-dev/sqlc/pull/4749) |
| sqlc-dev/sqlc | [catalog: skip LIKE columns already added by INHERITS](https://github.com/sqlc-dev/sqlc/pull/4748) |
| sqlc-dev/sqlc | [codegen/golang: map sized SQLite types like CHAR\(255\) and BOOLEAN\(2\)](https://github.com/sqlc-dev/sqlc/pull/4727) |
| sqlc-dev/sqlc | [compiler: resolve schema-qualified column refs in GROUP BY and ORDER BY](https://github.com/sqlc-dev/sqlc/pull/4726) |
| statelyai/xstate | [fix\(store\): compare undefined atom values instead of always notifying](https://github.com/statelyai/xstate/pull/6071) |
| sveltejs/svelte | [fix: don't count async work of an uncommitted fork in \`$effect.pending\(\)\`](https://github.com/sveltejs/svelte/pull/19703) |
| symfony/symfony | [\[Serializer\] Encode lists of comments in XmlEncoder](https://github.com/symfony/symfony/pull/69840) |
| temporalio/sdk-python | [Accept int values for Double typed search attributes](https://github.com/temporalio/sdk-python/pull/2304) |
| temporalio/sdk-typescript | [fix\(common\): don't drop the character after a lone high surrogate in TextEncoder.encode](https://github.com/temporalio/sdk-typescript/pull/2818) |
| textgen | [Fix prefix collisions in bare tool-call names](https://github.com/oobabooga/textgen/pull/7667) |
| TomWright/dasel | [Read a leading zero as decimal in toInt](https://github.com/TomWright/dasel/pull/617) |
| traefik/traefik | [Apply more\_\* header directives before add\_header](https://github.com/traefik/traefik/pull/14428) |
| traefik/traefik | [Trim quotes from add\_header header name](https://github.com/traefik/traefik/pull/14427) |
| tsenart/vegeta | [attack: make -rate=infinity mean an unlimited rate](https://github.com/tsenart/vegeta/pull/773) |
| typeorm/typeorm | [fix\(query-builder\): match quoted select alias when ordering paginated joins](https://github.com/typeorm/typeorm/pull/13141) |
| vacanza/holidays | [Update \`HolidaySum\`: keep operands' categories](https://github.com/vacanza/holidays/pull/4750) |
| valyala/fasthttp | [fix\(fasthttpproxy\): dial localhost directly with a proxy from the environment](https://github.com/valyala/fasthttp/pull/2722) |
| vektra/mockery | [fix: keep a lone pointer-constrained type parameter from parsing as an array](https://github.com/vektra/mockery/pull/1239) |
| vektra/mockery | [fix\(testify\): avoid name collision between Run callback and package named run](https://github.com/vektra/mockery/pull/1238) |
| wezterm/wezterm | [mux: measure get-pane-direction from the given pane, not the active one](https://github.com/wezterm/wezterm/pull/8478) |

</details>

<!-- OSS:PENDING:END -->

<!-- OSS:COUNTS:START -->

*48 merged OSS PRs · 90 open. Lists refresh hourly from GitHub; personal project PRs are excluded.*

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

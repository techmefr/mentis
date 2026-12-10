# nestjs-node-conventions — origin and source stamps

> Provenance of `skills/nestjs-node-conventions`. Read it when a rule has to be traced back to its source or
> checked for freshness (`skills/source-freshness`), never to apply a rule.

## Extension of 2026-10-02 (sections 5, 6, 7 and the additions to 2 and 4)

Primary source, read on 2026-10-02 from a shallow clone of the framework's documentation repository
(`nestjs/docs.nestjs.com`, `content/`, MIT licence), at the **NestJS 12** content (its migration guide moves from
11 to 12): the request lifecycle FAQ, the lifecycle events page, injection scopes, configuration, exception
filters, pipes, guards, interceptors, middleware, validation, serialization, the file upload and streaming page,
unit and end-to-end testing, the Prisma chapter (including the transactions and connection lifecycle sections),
the keep-alive connections FAQ, the standalone applications page, the logger, and the async-local-storage
recipe. Mechanisms and defaults are the framework's; the grouping, numbering, wording and mechanical checks are
ours. No text was copied.

What is ours, with no external source: the read-only audit method and its six passes (`07-testing-audit.md`),
the rule that an end-to-end test applies the entry point's global set-up, the real-database rule for data tests,
and the "deny by default, mark the public routes" framing (the framework's authentication chapter shows the
pattern).

**Facts that move, with their pin (NestJS 12).** The Standard Schema pipe and interceptor (new in 12), the
Prisma ORM 7 specifics (driver adapter required, config file name, no `beforeExit`, the `latest`-tag warning),
the shutdown-hook and signal behaviour, the request-scoped cost figure (about 5%), the force-close-connections
option per adapter.

**Not read, a stated gap.** Microservices, GraphQL and WebSocket pipelines, the CQRS and queues chapters, the
OpenAPI chapter, the authentication and authorization chapters beyond the public-route pattern, dynamic modules,
the discovery service, versioning, and the Prisma documentation itself (only the framework's chapter was read).
tRPC and Zod (sections 3) were not re-read in this pass.

**Refresh protocol.** Re-read the migration guide, the lifecycle events and request lifecycle pages and the
Prisma chapter of the next major; give each pinned fact above a verdict (`skills/source-freshness` section 3);
stamp the date even when nothing changed.

## Verification pass 2026-10-20
Re-opened the NestJS documentation repository (MIT, `LICENSE` re-read: Kamil Mysliwiec) pages for the request
lifecycle FAQ, pipes, validation, configuration, lifecycle events, exception filters, serialization, file upload
and streaming, the Prisma chapter, the keep-alive FAQ, provider scopes, unit testing and the migration guide; the
tRPC documentation on routers and validators (MIT, `LICENSE` re-read: Alex Johansson) and the Zod documentation
on inferring types (MIT, `LICENSE` re-read: Colin McDonnell). Confirmed: §2.1, §2.3, §2.5 to §2.7
(`disableErrorMessages` exists), §3.1 (`z.infer`), §3.3 (routers and `.input()`), §4.7 (single client
provider), §4.8 (lazy connect, `$disconnect` also disposes the adapter, no `beforeExit` in ORM 7), §4.10
(`latest` tag warning), §4.11 and §4.12 (three transaction forms, the three options, the cls transactional
plugin with a Prisma adapter), §5.1, §5.3 to §5.5, §5.7 to §5.12, §6.1 to §6.4, §6.5 (module order), §6.6 to
§6.12, §6.14, §6.15, §7.1, §7.3 and §7.6 (the five percent figure, the hook behaviour, the shutdown
sequence and the Windows signal list are on the pages read).
Corrected: §6.13 (force-close covers Fastify from 12.1 as an application option), §2.2 (the chapter ties
primitive conversion to auto-transformation and does not mention `@Type`; the `@Type` pairing stays as dogfood
evidence), §2.4 (the documentation allows both validation pipes together; "not both for one shape" is our rule).
Not stated on any page read, so still ours: that controller-level and route-level pipes also run in reverse
order (§5.2; the lifecycle FAQ states only the parameter order), the component-placement list (§5.6), the
repository and aggregate rules (§4.1 to §4.6), tRPC response unions and domain routers beyond the pages read
(§3.2, §3.4), the standalone-application rule (§6.16: the page was not reachable), and the whole read-only
audit method (§7, already declared ours).
Open point found in the migration guide: Nest 12 calls the init and shutdown hooks by component hierarchy
level, which can change the order that §6.5 describes (module by module, deepest imports first); re-check §6.5
against the guide before relying on that order between dependent modules.

## Original sources and dogfood record (sections 1 to 4)

Ideas taken from: a market NestJS skill catalogue (skills/nestjs-expert/SKILL.md) for the
module/controller/service architecture, constructor DI, `class-validator` DTOs, HTTP exceptions and
`Test.createTestingModule` tests; an advanced market TypeScript skill for the Zod/`z.infer` contracts,
discriminated unions and mapped types/type guards on Prisma models; a market React/Node skill catalogue
(prisma-development/SKILL.md for the schema/migrations/type-safe operations, trpc/SKILL.md for the
routers/procedures tree, zod-schema-validation/SKILL.md for validation at the boundaries). Mechanisms
rewritten, no copied text.

Dogfooded, 2026-09-10: first real dogfood, a small standalone NestJS 12 project (`UsersModule` with
controller/service/repository, a `CreateUserDto` validated with `class-validator`, a global
`ValidationPipe`, a simulated `WelcomeEmailQueue` job, `Test.createTestingModule` unit tests). Build,
lint and tests all pass; the module/DI/DTO/exception rules in §1-2 held with no rewrite needed. Two real
gaps found by practice and folded into §1.6 above: the current Nest CLI scaffold is ESM and needs `.js`
extensions on relative imports, and `isolatedModules` + `emitDecoratorMetadata` force `import type` for
any interface/type-alias used in a decorated signature (else `TS1272`). §3 (Zod/tRPC) and §4 (Prisma)
were not dogfooded here (no tRPC router, no Prisma schema in this small project) and still need a real
pass.

Dogfooded again, 2026-09-10 (agent `trinity`, its first real dispatch): built a `NotificationsModule`
(paginated query DTO, service, controller, in-memory repository, unit tests) on the same standalone
project. Build/lint/test all passed. One real gap found and folded into §2.2 above: a paginated query
DTO needs `ValidationPipe({ transform: true })` globally, not just `whitelist`/`forbidNonWhitelisted`,
or `@IsInt()` on a query param never passes since Express hands it in as a string.

Independent verification 2026-10-21: 12 checked, 12 matched, 0 corrected, 0 unverified. Open point on §6.5 hook order unchanged: the lifecycle page still describes module-by-module order, the migration guide says hooks are called by component hierarchy level

**Re-checked against the release notes on 2026-12-10, v12.1.3 to v12.6.3** (the GitHub releases of `nestjs/nest`; no
release page exists for v12.1.2): no rule became wrong. Completed: §5.11 (streamed object responses are serialised
from 12.5) and §6.13 (a third HTTP adapter, `@nestjs/platform-node`, exists from 12.3). Seen and not turned into
rules: at 12.2 the validation pipe stops echoing the target object in errors by default and rejects an array or a
primitive sent for a validated class, a scoped global filter only applies to controller exceptions, a global
enhancer that fails to instantiate stops startup, and a string file type matches to the end of the name; at 12.5
transient providers with durable dependencies are built per request. The documentation site was not re-read.
**Open point, outside the range:** the v12.0.0 notes say request-scoped WebSocket gateways are supported, which
seems to conflict with §6.9 ("Gateways ... must not be request-scoped"); not resolved here.

# Integration: Stack Specialist Plugins

| | |
|---|---|
| **What** | Separately installed plugins that hold technology-specific implementation guidance and official framework documentation for one stack |
| **Known specialist** | [`node-mentor`](https://github.com/miteshpatel13/node-mentor): Node.js, TypeScript, NestJS, Express, TypeORM/MySQL, Redis/BullMQ, Socket.IO, microservices, AWS, Docker. It vendors the official NestJS documentation (v12 and v11) |
| **Verified against** | `node-mentor` 0.4.0 |
| **Relationship** | Optional and independent in both directions. Engineering Mentor declares no dependency on any specialist, and a specialist must not require Engineering Mentor. Either plugin works alone |

## Responsibilities

Engineering Mentor answers **how software should be engineered**. A stack specialist answers **how a system in that stack should be implemented**. Neither restates the other.

| Concern | Engineering Mentor | Stack specialist (e.g. node-mentor) |
|---|---|---|
| Engineering principles, SOLID, clean architecture, design patterns | Owns | Applies them to the stack |
| System design and architecture review | Owns the review method and principles | Supplies framework structure (e.g. Nest modules, DI scopes) |
| Code review standard and severity taxonomy | Owns | Uses it; never redefines severities |
| Security governance, Mandatory rules | Owns | Names the framework mechanism for each control; may be stricter, never weaker |
| Testing strategy | Owns | Framework test tooling and patterns |
| Database governance (constraints, migration safety, indexing principles) | Owns | ORM and engine specifics (e.g. TypeORM, MySQL 8 locking) |
| Performance method (evidence first, targets) | Owns | Runtime specifics (event loop, heap, pool sizing) |
| Documentation standards, technical decision-making | Owns | — |
| Official framework documentation | **Never contains it** | Owns: vendored, version-pinned, searchable |
| Framework APIs, version differences, first-party packages | — | Owns |

## When a specialist is available

A specialist is available when its skills appear in the session's skill list (for node-mentor, skills named `node-mentor:*`). Don't assume one is installed. If one isn't, apply Engineering Mentor's guidance directly to the repository's actual technology, as always. Mention a specialist as an optional addition only when its absence limits the answer (for example, the user asks what the NestJS docs say).

When one is available and the work is in its stack:

- **Reviews** (`code-review`, `security-review`, `database-review`, `api-review`, `performance-review`, `architecture-review`, `testing-review`): run the Engineering Mentor review as usual, and consult the matching specialist skill for stack-specific checks and framework facts. For node-mentor, those are `nestjs-architecture`, `nestjs-security`, `nestjs-data`, `nestjs-redis-queues`, `nestjs-realtime-microservices` and `nestjs-production`, with `nestjs` for documentation lookup. Findings keep Engineering Mentor's severity taxonomy and precedence.
- **Framework facts**: take them from the specialist's official documentation for the project's framework version, not from memory.
- **Implementation**: implementation detail comes from the specialist. Engineering Mentor's standards remain the bar the result is reviewed against.

## Precedence when both are installed

This extends the order in `rules/AGENTS.md` and `docs/Governance Precedence Model.md` without changing it.

1. Explicit user request.
2. Security and safety requirements, and Mentor Mandatory rules.
3. Child repository requirements and architecture.
4. Official framework documentation for the project's framework version (facts about framework behavior, supplied by the specialist).
5. Engineering Mentor global standards.
6. Stack specialist recommendations (opinionated implementation practice).
7. General engineering best practices.

Rules:
- A specialist recommendation can add to or tighten a Mentor rule for its stack (a stack-specific instantiation). It cannot weaken a Mentor Mandatory rule. If it appears to, the Mentor rule applies, and the conflict is reported.
- When a specialist recommendation and a Mentor Advisory standard disagree, apply the Mentor principle, use the specialist's stack-specific form of it, and state the disagreement.
- Official documentation is a factual source, not a policy. A conflict between it and a Mentor standard usually means the standard's generic wording doesn't fit the framework: adapt the principle to the framework, per the Mentor Operating Model.

## Independence guarantees

- Engineering Mentor contains no framework documentation and no specialist source. Adding one would duplicate knowledge that the specialist versions and syncs.
- Every reference from Engineering Mentor to a specialist is conditional ("when available"). Every reference from a specialist to Engineering Mentor carries a fallback.
- Neither plugin manifest declares the other as a dependency, so there is no install-time or load-time cycle.

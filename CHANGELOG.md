# Changelog

## v0.7.0 — Price-aware scheduling across AWS and Runpod

The scheduler can place work on attached GPU workers by recorded hourly price and available slots. See the [release notes](docs/releases/v0.7.0.md) for configuration and local failover results.

## v0.6.0 — Operator-signed receipts

Added opt-in Ed25519 receipt signing, operator key rotation, and offline signature verification in the Python SDK. See the [release notes](docs/releases/v0.6.0.md).

## v0.5.0 — One-command GPU attachment

Attach existing AWS EC2 and Runpod GPU workers to the same control plane. See the [release notes](docs/releases/v0.5.0.md).

## v0.4.0 — Self-hosted inference and streaming chat

Added model discovery for chat clients, streaming chat completions on the existing scheduler, usage receipts for chat, and private tenant setup for operator-managed Runpod workers. See the [release notes and upgrade instructions](docs/releases/v0.4.0.md).

## Unreleased — First GPU experiment preparation

Adds real-mode HTTP overlap counters and optional redacted traces, configurable worker hard capacity, fresh protected/operator Prometheus observations, four-slot capacity-planner sizing, optional read-only Vast.ai/Lambda discovery and complete-quote comparison, and disabled-by-default experiment interruption supervision. Prepares verified-policy baseline/adaptive runs, read-only per-request timing/billing audits and an offline matched comparison. No wallet settlement/rate changes, paid resources, new active provider, automatic failover or real GPU results.

Adds a dated RunPod GPU availability/pricing review, pinned model/image compatibility evidence, a proposed zero-inbound-port Pod payload and launcher, control-plane environment overlay, 10/100/1,000-request test stages, measurement definitions, $10 all-in/120-minute limits, explicit approval scope and full teardown instructions. Records preparation checks and unresolved database/restart-supervision preflight work. No paid infrastructure or deployment was created.

## v0.3.0 — Merged to main; release unpublished

Opt-in deadline estimation/admission, bounded fairness/urgency, adaptive request dispatch, recommendation-only GPU capacity planning, internal quoted/invoiced unit economics, per-attempt/activity observations, tenant/operator dashboards, and deterministic six-scenario simulations. Migration 0006 is additive. Both new scheduling flags default false; no automatic paid provisioning, live payments or public deployment. See [review release notes](docs/releases/v0.3.0.md).

## v0.2.0 — 2026-10-23 — Hardened MVP prerelease

Audit fixes for stale workers, artifact identity, refunds/debt, provider recovery, callback transactions, scheduler locking, shared rate limits, metrics/proxy access, production secrets, and key rotation. Adds the recorded integration walkthrough, seven browser captures, SDK evidence, and the complete deployed Sites showcase source.

Validation: 56 passed / one real-GPU test skipped; lint, type checks, and dashboard build passed. Real GPU/provider, Stripe account, and OIDC validation remain pending. The hosted showcase retains owner-private access independently of GitHub visibility.

See [detailed release notes](docs/releases/v0.2.0.md).

## v0.1.0 — 2026-10-22 — MVP prerelease

Initial executable release: asynchronous inference API, durable PostgreSQL queue/scheduler, mock/vLLM workers, tenant identity/keys, prepaid accounting, Stripe test integration, signed callbacks, dashboard, SDK, provider guardrails, Compose, monitoring and runbooks.

Validation: 32 passed / 1 GPU test skipped in native and Python 3.12 Docker suites. Both 100-request HTTP smoke tests completed with zero ledger drift. Lint/type checks and dashboard build passed. External GPU/payment/provider/OIDC integration and beta review remain pending.

See [detailed release notes](docs/releases/v0.1.0.md).

## Unreleased — readiness validation, October23

- Live homepage/blog/article browser review with desktop/mobile evidence; prepared prototype/metadata/contrast/indexing fixes await publication confirmation.
- Private real-GPU experiment gate separated from public beta; safer watchdog ownership checks, extended engine/hardware telemetry.
- Optional provider discovery, simulation-only workload cost ranking, sequential/fixed/adaptive experiment preparation and offline full-cost economics.
- Exact-pod independent termination guard and private-alpha readiness checklist; no paid resources or benchmark claims.

## v0.3.0 prerelease — 2026-10-23

Packages opt-in scheduling, the engineering blog, multi-provider discovery, telemetry, private experiment safety and the full readiness report. Final validation:113 passed,1 real-GPU test skipped. See [detailed notes](docs/releases/v0.3.0.md). No GPU benchmark, production-readiness or savings claim; Site fixes remain unpublished.

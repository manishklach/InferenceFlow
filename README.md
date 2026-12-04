# InferenceFlow

**Run your own inference cloud, with every token accounted for.**

InferenceFlow serves chat completions and asynchronous inference batches through the same scheduler. For each completed request, an operator can verify the model, input and output token counts, and the recorded charge against its receipt. Start with the [local quickstart](#quickstart).

**v0.4.0** adds streaming chat and private tenants for operator-managed Runpod workers. Follow the [chat and receipts walkthrough](docs/execution-walkthrough.md#run-chat-and-check-its-receipt) or [attach your own GPU Pods](#attach-existing-runpod-gpu-pods). The [release notes](docs/releases/v0.4.0.md) describe the upgrade and verification scope.

Latest high-end follow-up: [H100 SXM smoke report](docs/validation/2026-10-27/h100-sxm-smoke-report.md). **10/10 real requests and receipts passed**, zero drift; larger stages were skipped by the time gate after cold startup. The pod is terminated. Posted RunPod GPU/disk cost **$0.67913**; displayed credit immediately after that run was **$7.46** (historical). This does not complete the sustained hardware comparison or demonstrate H100 savings.

Latest complete multi-stage GPU validation: [complete hosted A40 report](docs/validation/2026-10-27/a40-hosted-1010-report.md) and [aggregate measurements](docs/validation/2026-10-27/a40-hosted-1010-metrics.json). **1,010/1,010 real requests succeeded**, including a controlled worker interruption, with **1,010 verified receipts, 1,010 unique usage/capture records and zero wallet drift**. The independent watchdog terminated the pod; no paid resources remain. Displayed credit after that A40 run: **$7.94** (historical).

Matched 100-request arms averaged **46.80 seconds baseline concurrent** versus **53.31 seconds adaptive** from API receipt through completion: adaptive was **13.9% slower**. Pooled baseline output throughput was **2.67x sequential**. Posted full validation GPU/disk cost is **$0.21493**; the initial quote estimate was $0.21523. These results support supervised execution/audit demonstrations, **not a cheapest-inference or adaptive-savings claim**. Public beta, live Stripe and automatic provisioning remain disabled.

[Auditable execution receipts](docs/auditable-execution-receipts.md) preserve model identity, prompt/payload/output hashes, token usage and request settlement checks through the API and Python SDK. They are unsigned operator records, not independent attestation or proof of zero retention. Wallet algorithms are unchanged. The hosted experiment verified all 1,010 real receipts against results and a separate SQL audit. This is a defensibility foundation; customer value and competitive economics remain to be established.

The code passed **254 tests** (one real-GPU pytest skipped), **31 scheduler-v2 regressions**, lint/type checks, the dashboard production build and a **40/40 mock hosted rehearsal with 40 verified receipts** before the real run. Real GPU evidence is in the separate experiment report above.

Latest [DeepInfer compatibility and budget readiness](docs/validation/2026-10-27/deepinfer-readiness.md): source/CPU checks passed, native CUDA build and GPU execution unverified. No four/eight-B200 stock at the check; even five minutes on four B200s exceeds funds above the $5 floor. Current displayed credit: **$7.26**. No paid resources created.

## Model-specific throughput tooling

The [evidence-driven throughput controller](docs/performance/model-throughput-controller.md) provides a working offline profiler, bounded benchmark client, hash-bound evidence review and token-aware dispatch replay. Synthetic data cannot qualify a profile; live scheduling is unchanged. Latest DeepSeek has a pinned proposal manifest, with runtime/hardware validation still blocked. No throughput improvement or GPU savings is claimed.

## Earlier experiment evidence

| Experiment | Outcome |
| --- | --- |
| [A40 REST log-contract failure](docs/validation/2026-10-27/a40-log-contract-report.md) | Model initialized; zero customer admissions. Invalid source query fixed before the completed run. |
| [A40 HTTP startup retry](docs/validation/2026-10-26/hosted-a40-retry-report.md) | Zero admissions; independent cleanup confirmed. |
| [A40 networking readback failure](docs/validation/2026-10-26/hosted-a40-startup-report.md) | Zero admissions; provider response handling fixed. |
| [Partial H100 run](docs/validation/2026-10-26/h100-report.md) | 110/110 succeeded; comparison stages incomplete. Posted GPU/disk cost $1.36398. |
| [Earlier A40 smoke](docs/validation/2026-10-25/third-a40-smoke-report.md) | 10/10 succeeded with four active sequences; later stages not admitted. |
| [Second L4 run](docs/validation/2026-10-25/second-gpu-report.md) | 410/410 succeeded with interruption recovery and no ledger drift; adaptive slower. Posted provider cost $0.21400138374883682. |
| [First L4 run](docs/validation/2026-10-25/real-inference-report.md) | Initial real baseline evidence; subsequent recovery fixes documented separately. |

[Hosted stage execution](docs/experiments/hosted-stage-driver.md) keeps the driver, telemetry, policy transitions and audits on GitHub. Provider read authority and independent cleanup credentials stay separate. GitHub protected environments require owner review. The owner has given standing financial approval while preserving a **$5 RunPod credit floor**, with fresh quote/balance/pending-cost checks, one pod at a time and an authenticated armed watchdog before each manual creation. The provider does not enforce that floor. Hard-deadline, provider-outage and all possible failure paths are not claimed live-proven.

Licensed under [Apache License 2.0](LICENSE); model weights, images and dependencies retain their own licenses. [Three extraction customer hypotheses and interview guide](docs/research/auditable-extraction-discovery.md) remain research only. [Download v0.3.0 prerelease and release notes](https://github.com/manishklach/InferenceFlow/releases/tag/v0.3.0).

## October 24 local backend validation (historical)

An isolated Docker backend and temporary HTTPS connection passed **14 mock checks**, including 10 completed requests, outbound worker authentication, idempotency and ledger reconciliation. The complete backend suite passed **128 tests with 1 real-GPU test skipped**; the targeted safety/readiness suite passed 23 tests. The [reusable local rehearsal](docs/local-backend-rehearsal.md) generates private credentials only under ignored `.runtime/`, blocks development login/payment routes, and supervises automatic shutdown. See the [dated report](docs/validation/2026-10-24/local-backend-report.md). A subsequent [genuine staging OIDC login](docs/validation/2026-10-24/staging-auth-report.md) passed with owner-restricted access, a protected wallet read and zero reconciliation drift. Those were the preparation blockers at that date; the October 25 reports above record real-mode staging and successful live teardown. This rehearsal used mock inference; no GPU inference performance or cost advantage is claimed.

## October 23 readiness validation (historical)

**NOT READY — BLOCKERS REMAIN.** Final local validation: **113 tests passed, 1 real-GPU test skipped**. See [the complete live-site, scheduling, provider and GPU approval report](docs/validation/2026-10-23/readiness-report.md), [website screenshots and issue register](docs/validation/2026-10-23/website-report.md), [provider architecture](docs/architecture/providers.md), [first-GPU economics](docs/economics/first-gpu-economics.md) and [future private-alpha checklist](docs/releases/private-alpha-checklist.md). At that date, website fixes awaited publication and real GPU inference, savings, remote staging and independent cleanup were unverified; no paid GPU had been created. Current evidence is linked at the top of this README.

Private experimental real mode now has a separate `REVIEWED_GPU_EXPERIMENT_ENABLED` gate; public beta, Stripe and auto provisioning remain off. Worker metrics include cumulative engine tokens, overlap/idle and hardware memory. Provider selection remains simulation-only; optional providers cannot create/terminate or execute. Customer wallet/settlement algorithms are unchanged.

**Submit inference batches. Track execution. Pay for completed tokens.**

A prepaid asynchronous text-inference platform built with FastAPI, PostgreSQL, a durable scheduler, outbound GPU workers, vLLM, and Next.js.

[![CI](https://github.com/manishklach/inferenceflow/actions/workflows/test.yml/badge.svg?branch=main)](https://github.com/manishklach/inferenceflow/actions/workflows/test.yml)
![Release](https://img.shields.io/badge/release-v0.3.0--prerelease-blue)
![Python](https://img.shields.io/badge/Python-3.12-3776AB)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1)

[Quickstart](#quickstart) · [Architecture](#architecture) · [API and SDK](#api-and-sdk) · [Testing](#testing-and-validation) · [GPU deployment](docs/gpu-deploy.md) · [Release notes](docs/releases/v0.3.0.md)

> **MVP prerelease:** mock execution, staging OIDC, live L4 baseline inference/accounting and independent provider teardown have passed validation. GPU reconnect/recovery, matched policy comparisons, 1,000-request completion, external payments and sustainable economics remain unvalidated. Limited measured performance is in the dated real-inference report; no pricing advantage or production-readiness claim is made.

## v0.3 on main: sub-hour scheduling

The [multi-provider and batching readiness report](docs/microbatching-readiness.md) distinguishes implemented/tested behavior and provides the manual comparison procedure. Worker overlap traces, engine metrics, four-slot limits, read-only billing audits and optional-provider discovery contracts are included. **Runpod remains the only selectable execution provider; optional paid mutations, automatic failover and provisioning remain disabled.** The October 25 L4 test measured four active sequences and sub-hour completion for two baseline stages only; adaptive benefits, larger-load reliability and cost advantage remain unproven.

V0.3 adds an **opt-in 60-minute best-effort objective**, explicit admission predictions, adaptive concurrency, recommendation-only capacity planning, and internal GPU economics. It preserves the existing queue, worker fences, idempotency and wallet ledger. [PR #3](https://github.com/manishklach/InferenceFlow/pull/3), the engineering blog and readiness pull requests are merged into `main`. No paid capacity or public deployment is activated. The v0.3.0 prerelease identifies its original source snapshot; subsequent merged fixes do not move that release tag.

- [Scheduler architecture and gap analysis](docs/architecture/scheduler-v2.md) · [editable Mermaid diagram](docs/architecture/scheduler-v2.mmd)
- [Simulation comparison](docs/performance/simulation-results.md) · [raw seeded results](docs/performance/simulation-v0.3-seed42.json) · [real-GPU experiment plan](docs/performance/benchmark-plan.md)
- [GPU unit economics](docs/economics/unit-economics.md) · [product objective and limits](docs/product/60-minute-inference.md)
- [Why we're building InferenceFlow](docs/blog/why-we-built-inferenceflow.md) · [v0.3 release notes](docs/releases/v0.3.0.md)

Apply migration 0006 and restart API/scheduler/worker together. To try v2 locally, add the following to `.env` before starting Compose or the native services:

~~~dotenv
SCHEDULER_V2_ENABLED=true
ADAPTIVE_DISPATCH_ENABLED=true
DEFAULT_COMPLETION_TARGET_SECONDS=3600
ESTIMATOR_CALIBRATED=false
PROVISIONING_ENABLED=false
STRIPE_ENABLED=false
~~~

Both new flags default **false**. Disabling them restores prior scheduling/default-target behavior; existing accepted targets and rates remain intact. Missing mock GPU telemetry conservatively limits adaptive dispatch to two slots. vLLM retains token-level continuous batching.

New submissions return `admission` with best-effort outcome, estimated duration (or unknown), calibration status, source and reasons. Set `admission_policy="reject_if_at_risk"` to receive an actionable 503 **before credit reservation** if the requested target cannot be confidently supported. Uncalibrated estimates cannot satisfy strict admission. This is not an SLA.

The dashboard shows tenant queue/risk/latency/attainment measures. Its separate operator panel requires the metrics credential for capacity, GPU activity, cost and margin reports; tenant credentials cannot read other customers' data. The same report is available to trusted operators via `python -m packages.common.cli scheduling-report`. Quotes, invoices, sampled activity, mock data and missing coverage are distinguished.

Run reproducible offline experiments without a GPU or database:

~~~bash
python -m scripts.benchmark_scheduler --seed 42 --count 240 --output .runtime/benchmark-v03.json
~~~

The [implementation report and file manifest](docs/implementation-v0.3.md) records validation and remaining work. [View the unmodified scheduling dashboard capture](docs/media/v03/scheduling-full.png).

The six-scenario comparison is synthetic: some changes regress some metrics. It is not GPU evidence; use the dated real-GPU reports above for measured results. General reliability and competitive cost advantage remain unproven. Follow the [benchmark plan](docs/performance/benchmark-plan.md) before real-GPU calibration or spending.

## First real GPU experiment — baseline passed, recovery blocked

See the [October 25 results, evidence, failure analysis and cleanup proof](docs/validation/2026-10-25/real-inference-report.md). Preparation history below is not a current quote or permission to create another pod.

For the current six-run baseline/adaptive 10/100/1,000 comparison and optional worker-interruption gate, follow [the readiness report](docs/microbatching-readiness.md#first-manually-approved-runpod-comparison-exact-sequence). Its policy-verified instructions supersede the earlier single-policy sequence. Customer wallet/rate/settlement behavior is unchanged; physical inference may retry while customer usage/capture must remain unique. All new real-mode commands require explicit approval, valid private credentials and independent provider teardown within the $10 ceiling.

**Original selection:** [RTX 4090 Community](docs/rtx4090-community-experiment.md) had no available capacity at its historical $0.34/hour quote. Subsequent explicit approval used an L4 Secure pod at $0.59/hour GPU plus $0.011/hour temporary disk. The pinned model initialized with context 10,240 and four resident sequences. Historical proposals are superseded by the October 25 results. Gated tools remain in `scripts/gpu_experiment.py`; no wallet/billing implementation changed.

The [first-GPU runbook](docs/first-gpu-experiment.md) records the repository review, dated RunPod stock/price snapshot, pinned model/container checks, worker connection instructions, staged 10/100/1,000-request test plan, measurement definitions, budget controls and complete termination procedure.

The October 23, 2026 snapshot recommended one Secure Cloud **L40S 48 GB at $1.09/hour compute** because the final reads showed no L4 or RTX 4090 stock. This is a historical quote, not reserved capacity or a verified performance-per-dollar advantage. Price, stock and placement must be checked again before any approved creation.

Review the [proposed RunPod v2 payload](infra/first-gpu/runpod-pod.proposed.json), [in-Pod launcher](infra/first-gpu/launch.sh), and [control-plane environment overlay](infra/first-gpu/control-plane.env.example). They request one GPU, 80 GB ephemeral disk, no persistent volumes and no exposed inbound ports. Keep `PROVISIONING_ENABLED=false` and `STRIPE_ENABLED=false`. Replace connection/credential placeholders securely only after approval; never commit a rendered credential-bearing payload.

The ceiling remains **$10 all-in and 120 minutes maximum**; RunPod does not guarantee this experiment cap. Earlier approved pods were removed; the second inference rental lasted about 21.5 minutes. Worker recovery passed in that run; durable staging supervision is the remaining execution blocker. Live payments remain disabled and untested.

Previous full-suite validation reached 162 passing tests with one gated GPU pytest skipped. The real GPU loader and read-only audits were executed separately on October 25; their results do not imply that every GPU or recovery scenario passed.

## What it does

Customers submit independent chat-generation requests, receive a job ID immediately, and retrieve ordered results while the platform owns queueing, execution, recovery, metering, and prepaid accounting. Workloads include document extraction, classification, enrichment, summaries, and synthetic-data batches that tolerate asynchronous completion.

| Area | Included |
|---|---|
| API | 1–100 requests/job, idempotency, partial results, pagination, JSONL, cancellation |
| Identity | OIDC code + PKCE/state/nonce, local sign-in, memberships, one-time API keys |
| Scheduling | Model affinity, weighted fairness/aging, deadlines, concurrency and KV-cache pressure caps |
| Workers | Outbound async agent, deterministic mock, private vLLM, canary, lease recovery |
| Accounting | Integer micro-USD, immutable ledger/rates, atomic capture/release, audited reconciliation |
| Payments | Gated Stripe test Checkout, verified webhooks, deduplication, refunds, dispute freeze |
| Callbacks | Registered HTTPS, HMAC, IP pinning, SSRF/rebinding protection, durable retries |
| Operations | Provider kill switch/caps, watchdog, Prometheus, optional OTLP, content retention |
| Tools | Next.js dashboard, Python SDK, OpenAPI, Compose, CI, tests and runbooks |

## Live showcase

[Open the deployed InferenceFlow Site](https://inferenceflow-execution.abc123xyza.chatgpt.site/) — currently owner-private. Making this repository public does not grant access to the hosted Site.

The responsive showcase includes an interactive execution replay, seven actual dashboard captures, Python/cURL integration examples, and downloadable evidence. Its [complete static source](sites/inferenceflow/) is included here. The replay uses recorded mock data; the Site does not host the API, database, GPU workers, or payment services.

Preview the Site locally from the repository root:

~~~bash
python -m http.server 8093 --bind 127.0.0.1 --directory sites/inferenceflow/dist
~~~

Open http://127.0.0.1:8093. Hosting identity is preserved in `sites/inferenceflow/.openai/hosting.json`; pushing to GitHub does not automatically redeploy Sites.

## Watch the execution flow

The [recorded walkthrough](docs/execution-walkthrough.md) follows sign-in → prepaid reservation → queued job → worker execution → results → metering and billing, with seven real browser captures, the actual SDK/JSONL evidence, integration diagrams, and commands to reproduce it locally. An [interactive screenshot player](docs/walkthrough.html) is included (serve `docs/` locally to play it).

![A completed mock inference job with usage and settled credits](docs/media/walkthrough/05-completed-billing.jpg)

This local recording completed four requests and canceled one: 124 microUSD total synthetic charge, zero remaining reservations/debt, and no reconciliation drift. It used seeded credits and mock inference; no GPU capacity or Stripe payments were used. The guide separately explains real GPU, OIDC, Stripe and callback integration.

## Quickstart

Requires Git, a running Docker Engine with Compose v2, and free local ports **3000**, **8080**, and **55432**. Mock mode requires no GPU or external service account.

~~~bash
git clone https://github.com/manishklach/inferenceflow.git
cd inferenceflow
cp .env.example .env
docker compose up --build -d
docker compose exec api python -m packages.common.cli seed
~~~

PowerShell users can copy the environment template with:

~~~powershell
Copy-Item .env.example .env
~~~

The seed command creates **developer@example.local**, adds **$10 in test funds**, and prints a new API key once. Funding is idempotent for its default reference: rerunning creates another key without duplicating that funding entry. Store the displayed key securely.

| Service | URL |
|---|---|
| Dashboard | http://localhost:3000 |
| Interactive API docs | http://localhost:8080/docs |
| OpenAPI | http://localhost:8080/openapi.json |
| Readiness | http://localhost:8080/readyz |
| Metrics | http://localhost:8080/metrics (requires METRICS_TOKEN bearer credential) |

Sign in as developer@example.local, submit a sample, and inspect tokens, charges, results, and ledger. Local outputs start with **MOCK**; rates are test fixtures.

### Prove the complete flow

~~~bash
docker compose exec api python scripts/docker_smoke.py
~~~

This submits 100 requests over HTTP, waits for the separate scheduler/worker, retrieves results, and reconciles the ledger. Recorded result:

~~~json
{
  "completed": 100,
  "captured_micro_usd": 2500,
  "usage": {"input_tokens": 3690, "output_tokens": 6900},
  "ledger_drift": 0
}
~~~

The charge is **$0.002500 at synthetic test rates**, not a public service price or GPU cost measurement.

~~~bash
docker compose logs --tail=100 api scheduler callbacks worker
docker compose down
docker compose up -d
~~~

Stopping preserves the PostgreSQL named volume. Retain it to keep accounts, jobs, and accounting history.

## Audit fixes and upgrades

The [audit remediation guide](docs/audits/2026-10-22-remediation.md) describes all ten fixes, migration 0005, worker protocol changes, secret rotation, and remaining infrastructure validation. Existing deployments must stop old API/scheduler/worker processes, back up PostgreSQL, apply migrations, and restart all services together. Old worker enrollment credentials must be replaced for production. Run the new callback process as well as the scheduler.

Customer sessions and API keys now share a PostgreSQL-backed allowance of 120 requests per tenant per UTC minute across API replicas. Refunds/disputes freeze the account and cancel outstanding work without further customer capture; consumed reversed funds become journaled debt. Authenticated wallet responses include debt_micro_usd.

## Architecture

~~~mermaid
flowchart LR
    C[SDK / dashboard] --> A[FastAPI]
    A --> P[(PostgreSQL)]
    S[Scheduler] --> P
    W[Outbound worker] -->|poll / heartbeat / finalize| A
    W --> M{Execution mode}
    M --> L[Local mock]
    M --> V[Private vLLM / NVIDIA]
    ST[Stripe test Checkout] -->|verified webhook| A
    P --> H[Callback delivery worker]
    H --> CB[Signed customer callbacks]
    G[Independent watchdog] --> R[GPU provider]
~~~

PostgreSQL provides durable work and transactional SKIP LOCKED leases. The worker keeps one model warm and calls vLLM concurrently so the engine performs continuous batching.

1. Validate the batch, count tokens, snapshot rates, and atomically reserve the maximum charge.
2. Assign a lease with an increasing fencing epoch; perform inference outside DB transactions.
3. Accept finalization only from the current worker/epoch with a valid lease.
4. Atomically persist output/usage, capture once, and release unused funds.
5. Recover abandoned work with bounded retries/backoff and reject stale completion.

**Execution is at least once; accounting is exactly once.** Crashes can repeat physical inference, but fencing and unique accounting references prevent repeated capture.

~~~mermaid
stateDiagram-v2
    [*] --> queued
    queued --> leased
    leased --> running
    leased --> queued: lease recovery
    running --> queued: retryable failure
    queued --> canceled
    leased --> canceled
    queued --> expired
    leased --> expired
    running --> succeeded
    running --> failed
    running --> billing_pending: inconsistent usage
    billing_pending --> succeeded: audited capture
    billing_pending --> failed: audited release
~~~

Targets are best effort. Unstarted work past target expires without capture. Running work can finish late, including after cancellation, and can be billed if its output is returned.

## API and SDK

### Send a chat request and check its receipt

After the quickstart, set `INFERENCEFLOW_API_KEY` to the key printed by the seed command. This Python 3.9+ example uses the standard library and the local mock worker. Set `INFERENCEFLOW_BASE_URL` to your deployment's API origin to use its workers instead.

```python
import json
import os
import uuid
from urllib.request import Request, urlopen

origin = os.getenv("INFERENCEFLOW_BASE_URL", "http://localhost:8080").rstrip("/")
headers = {"Authorization": "Bearer " + os.environ["INFERENCEFLOW_API_KEY"]}

def call(path, payload=None, key=None):
    data = json.dumps(payload).encode() if payload is not None else None
    request = Request(origin + path, data=data, headers=headers)
    if data is not None:
        request.add_header("Content-Type", "application/json")
    if key:
        request.add_header("Idempotency-Key", key)
    with urlopen(request, timeout=135) as response:
        return json.load(response)

model = call("/v1/models")["data"][0]["id"]
key = str(uuid.uuid4())  # Reuse this key if retrying this same request.
reply = call("/v1/chat/completions", {
    "model": model,
    "messages": [{"role": "user", "content": "What is a GPU worker?"}],
    "max_tokens": 64,
}, key)
print(reply["choices"][0]["message"]["content"])

job_id = reply["id"].removeprefix("chatcmpl-")
receipt = call(f"/v1/jobs/{job_id}/receipts")["items"][0]["receipt"]
assert reply["usage"]["prompt_tokens"] == receipt["usage"]["input_tokens"]
assert reply["usage"]["completion_tokens"] == receipt["usage"]["output_tokens"]
print(receipt)
```

Chat returns a complete response by default. Set `"stream": true` to receive server-sent events with text in `choices[0].delta.content`. A successful stream ends with a finish reason and `[DONE]`. Use the completion ID to retrieve the receipt and token counts for either response format. The API waits up to 120 seconds. If the client times out or a stream is interrupted, retry with the original payload and idempotency key and read the replacement response from the beginning.

Customer calls use a Bearer API key. Submissions also require an Idempotency-Key header. Dashboard and worker authentication are separate.

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /v1/models | Revision, limits, rates, mode |
| POST / GET | /v1/jobs | Submit batch / list history |
| GET | /v1/jobs/{id} | Progress, usage and accounting |
| GET | /v1/jobs/{id}/results | Ordered paginated partial results |
| GET | /v1/jobs/{id}/results.jsonl | Authenticated download |
| POST | /v1/jobs/{id}/cancel | Best-effort cancellation |
| GET | /v1/wallet, /v1/wallet/transactions | Balances and ledger |
| POST / GET / DELETE | /v1/keys and /v1/keys/{id} | Dashboard-only key management |
| POST | /v1/webhook-destination | Register callbacks |
| POST | /v1/billing/checkout-session | Gated test top-up |

Sample payload: [examples/request.json](examples/request.json).

~~~bash
export INFERENCEFLOW_API_KEY='<key from seed or dashboard>'
curl -X POST http://localhost:8080/v1/jobs \
  -H "Authorization: Bearer $INFERENCEFLOW_API_KEY" \
  -H 'Content-Type: application/json' \
  -H 'Idempotency-Key: example-job-001' \
  --data-binary @examples/request.json
~~~

HTTP 202 returns a job ID and reservation. A repeated key/body returns the same job; a changed body under that key returns 409. See [API contract](docs/api.md) and [OpenAPI export](docs-openapi.json).

The SDK is included here; no PyPI publication is claimed. Create/activate a virtual environment, then install:

~~~bash
python -m pip install -e '.[dev]'
~~~

~~~python
import os
from packages.python_sdk import InferenceFlowClient

with InferenceFlowClient(os.environ["INFERENCEFLOW_API_KEY"]) as client:
    job = client.create_job(requests=[{
        "custom_id": "doc-001",
        "messages": [{"role": "user", "content": "Summarize this document."}],
        "max_output_tokens": 128,
    }], tier="economy")
    print(client.wait_for_job(job["id"], timeout=300))
    print(client.get_results(job["id"]))
    print(client.get_wallet())
~~~

The client generates idempotency keys and retries transient failures. It also supports catalog/status/cancellation. The batch example submits 100 requests:

~~~bash
python examples/batch.py
~~~

## Billing and defaults

Money uses integer micro-USD: USD 1 = 1,000,000 units. Rates are per million tokens and snapshotted at acceptance.

~~~text
reserve = ceil(prompt_tokens × input_rate / 1,000,000)
        + ceil(max_output_tokens × output_rate / 1,000,000)
capture = ceil(engine_input_tokens × input_rate / 1,000,000)
        + ceil(engine_output_tokens × output_rate / 1,000,000)
release = reservation − capture
~~~

Missing/inconsistent usage enters billing_pending, holds its reservation, and requires audited reconciliation; no customer charge is guessed. Failed attempts cost the operator without a customer token charge. Refunds/disputes freeze affected accounts and audit shortfalls.

| Default | Limit |
|---|---|
| Requests/job / body | 1–100 / 5 MiB |
| Prompt / output tokens | 8,192 / 2,048 |
| Pending / in-flight per tenant | 2,000 / 16 |
| Lease TTL / attempts | 60 seconds / 3 |
| Standard / economy target | Legacy: 30 minutes / 24 hours; opt-in v2: configurable 60 minutes, best effort |
| Content retention / GPUs | 7 days / 1 active GPU |

Read [billing invariants and reconciliation](docs/billing.md) before enabling payments.

## Configuration and real integrations

### Attach an AWS EC2 GPU worker

An existing NVIDIA GPU EC2 instance can serve the same queue as a Runpod worker. Configure the control plane and tenant using the private worker instructions below. On EC2, install the same repository revision and worker dependencies, start vLLM with the same pinned model and tokenizer, and point `CONTROL_PLANE_URL` and `WORKER_BOOTSTRAP_TOKEN` at that deployment. Use the vLLM settings in the Runpod example below, omitting its `RUNPOD_POD_ID` exports. After vLLM passes its health check, start the worker:

```bash
export WORKER_PROVIDER=aws
unset WORKER_ID PROVIDER_INSTANCE_ID
python -m apps.worker.main
```

The worker requests an IMDSv2 token and reads the EC2 instance identity document. Its default worker and receipt instance ID is `aws:<region>:<instance-id>`. Enable the instance metadata endpoint and make it reachable from the worker process. Each worker independently registers its available request slots; clients keep using the same tenant key and chat or batch URL. The EC2 integration attaches existing capacity and requires no AWS access keys. Manage instance startup, shutdown and charges in your AWS account. [AWS instance metadata documentation](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-service.html)

### Attach existing Runpod GPU Pods

Use the same InferenceFlow revision on the API, scheduler and workers. On the control plane set `EXECUTION_MODE=vllm`, `SELF_HOSTED_WORKERS_ENABLED=true`, `MODEL_REPO=Qwen/Qwen3-4B` and `MODEL_REVISION=1cfa9a7208912126459214e8b04321603b3df60c`. Keep Stripe, automatic provisioning, public beta and reviewed experiment mode disabled for this private deployment. Configure a strong worker bootstrap token and expose the control plane over authenticated HTTPS for remote workers. Restart the API and scheduler with these settings. The control plane needs access to the pinned tokenizer.

On the control plane, create a private API tenant with an initial internal allowance. The command prints the tenant key once. Reusing the tenant name and funding reference issues a new key without adding the allowance a second time.

```bash
docker compose exec api python -m packages.common.cli private-tenant \
  --tenant-name first-client --reference initial --micro-usd 10000000
```

On each operator-managed GPU Pod, use the same model settings and a GPU environment with vLLM installed. Install the repository's worker dependencies in a separate Python environment. Run the following from the checkout with that worker environment active. Supply `CONTROL_PLANE_URL` and `WORKER_BOOTSTRAP_TOKEN` through the Pod's environment. Each Pod connects outbound to the API.

```bash
export EXECUTION_MODE=vllm ENVIRONMENT=staging
export MODEL_REPO=Qwen/Qwen3-4B MODEL_REVISION=1cfa9a7208912126459214e8b04321603b3df60c
export WORKER_ID="runpod-${RUNPOD_POD_ID:?}" PROVIDER_INSTANCE_ID="$RUNPOD_POD_ID"
export WORKER_CAPACITY=4 VLLM_URL=http://127.0.0.1:8000
export VLLM_API_KEY="$(python -c 'import secrets; print(secrets.token_urlsafe(48))')"
export SERVED_MODEL_NAME="$(python -m packages.common.identity)"
```

In this environment, start the Pod's vLLM executable with the following arguments. Keep it running alongside the worker process, passing the same generated API key to both.

```bash
vllm serve "$MODEL_REPO" --host 127.0.0.1 --port 8000 --api-key "$VLLM_API_KEY" \
  --revision "$MODEL_REVISION" --tokenizer-revision "$MODEL_REVISION" \
  --served-model-name "$SERVED_MODEL_NAME" --max-model-len 10240 --max-num-seqs 4
```

Once the engine is healthy, run `python -m apps.worker.main` in the worker environment. It checks the model identity and runs a generation canary before registering. Repeat on a second Pod to make both workers available behind the same chat URL. Clients authenticate with an InferenceFlow tenant key. The worker only needs the bootstrap credential and its local engine key.

Copy [.env.example](.env.example); keep .env out of Git.

| Setting | Purpose / safe default |
|---|---|
| DATABASE_URL | PostgreSQL; Compose overrides its internal host |
| SECRET_KEY | Dashboard/PKCE signing only; replace development value before deployment |
| EXECUTION_MODE | mock locally, vllm for attached capacity |
| MODEL_REVISION | mock-v1 locally, exact reviewed SHA in real mode |
| WORKER_BOOTSTRAP_TOKEN | Separate worker credential; rotate before deployment |
| PROVISIONING_ENABLED | **false** |
| MAX_ACTIVE_GPUS | **1**, including creation intents |
| MAX_DAILY_GPU_SPEND_USD | Quote-based ceiling, initially **25** |
| STRIPE_ENABLED / PUBLIC_BETA_ENABLED | **false** / **false** |
| OIDC_* | Provider/client, issuer/audience, redirect settings |
| OTEL_EXPORTER_OTLP_ENDPOINT | Optional collector; install the observability extra first |

Follow [GPU deployment](docs/gpu-deploy.md) for pins, private vLLM, outbound worker, TLS/network isolation, smoke/restart testing, and shutdown. See [model/image lock](infra/model-lock.json).

~~~bash
# Downloads only the pinned tokenizer; no weights or rental.
python -m pip install -e '.[gpu]'
python scripts/check_tokenizer.py
~~~

Real GPU testing requires approved spending and attached infrastructure. RUN_GPU_E2E=1 opts in after configuration. Stripe stays test-only and grants credits only from verified paid webhooks. Managed OIDC validates PKCE/state/nonce/signature/issuer/audience/expiry. Development sign-in and seeding stay local-only.

## Testing and validation

| Check | Recorded result |
|---|---|
| v0.3 native PostgreSQL suite | **78 passed; 1 GPU test skipped** |
| Existing platform suite with v2 enabled | **31 passed** |
| Pre-v0.3 audit baseline | **56 passed; 1 GPU test skipped** |
| Earlier v0.1.0 Python 3.12 Docker suite | **32 passed; 1 GPU test skipped** (before audit fixes) |
| Native + Docker 100-request HTTP smoke | Succeeded; zero ledger drift |
| Ruff / mypy | Passed |
| Dashboard build / TypeScript | Passed |
| npm production audit | Zero reported vulnerabilities at validation time |
| Exact real tokenizer | Loaded; checked prompt counts 18 tokens |
| GPU / external service integration | Pending |

Coverage includes auth, isolation, idempotency, ordering, concurrent reserves/submissions/finalizers, rounding, immutable ledger, crash recovery, stale epochs, retries, partial success, cancellation, deadlines, signed payments, OIDC, SSRF/rebinding/redirects, callbacks, logging, limits, retention, migrations, and KV-cache pressure.

~~~bash
# Create once; skip if this dedicated test database exists.
docker compose exec postgres createdb -U inferenceflow inferenceflow_test
docker compose exec api python -m pytest -q
docker compose exec api python -m ruff check .
docker compose exec api python -m mypy apps packages
docker compose exec api python -m packages.common.cli reconcile
~~~

Tests apply migrations and truncate only a separate database ending _test. TEST_DATABASE_URL customizes its connection. PostgreSQL is required; SQLite is not used to approximate locking.

For native checks, install the dev extra, then run make test lint typecheck or the matching python -m commands. Build the dashboard separately:

~~~bash
cd apps/dashboard
npm ci
npm run build
~~~

## Native development

Requires PostgreSQL 16, Python 3.12 (3.11 development compatibility), Node.js 22 and npm. Create/activate .venv, copy the environment template, and configure DATABASE_URL.

~~~bash
python -m pip install -e '.[dev,gpu]'
python -m alembic upgrade head
python -m packages.common.cli seed
~~~

Run in separate terminals from the root:

~~~bash
python -m uvicorn apps.api.main:app --host 127.0.0.1 --port 8080
python -m apps.scheduler.main
# In another terminal:
python -m apps.callbacks.main
# Start after API readiness succeeds:
python -m apps.worker.main
~~~

In another terminal run npm ci and npm run dev from apps/dashboard. The temporary native smoke harness starts its own API/scheduler/worker and cleans them up; run it with ports free:

~~~bash
python scripts/local_demo.py
~~~

## Operations and troubleshooting

- **Docker connection:** start your engine/Desktop and verify docker info.
- **Occupied ports:** stop native previews before normal Docker deployment.
- **No credits:** use the exact seeded email or seed the intended development account.
- **Queued work:** inspect logs, readiness, revisions, heartbeats and KV-cache pressure.
- **Billing pending:** follow [audited procedures](docs/billing.md); never edit ledger rows.
- **Monitoring:** enable the observability Compose profile; Prometheus is at http://localhost:9090. See [alerts](infra/alerts.yml).
- **Traces:** install the observability extra, configure an OTLP HTTP collector, restart API.
- **GPU leaks:** use an independent watchdog, dedicated account and provider-side limits/alerts. Control-plane ceilings cannot guarantee billing stops during outages.

## Repository and documentation

~~~text
apps/api/                 FastAPI and OIDC
apps/scheduler/           Dispatch, recovery, callbacks, watchdog
apps/worker/              Agent, mock/vLLM engines, telemetry
apps/dashboard/           Next.js + TypeScript interface
packages/common/          DB, auth, ledger, providers, metrics
packages/python_sdk/      InferenceFlowClient
migrations/               Alembic revisions
infra/                    Dockerfile, model pins, Prometheus
scripts/                  Smoke tests and tokenizer check
tests/                    API, accounting, concurrency, security, migrations
examples/                 SDK example and API payload
docs/                     Contracts, deployment, runbooks, release notes
~~~

- [Implementation evidence and boundaries](IMPLEMENTATION_STATUS.md)
- [Architecture](docs/architecture.md), [API](docs/api.md), [OpenAPI](docs-openapi.json)
- [Billing](docs/billing.md), [GPU deployment](docs/gpu-deploy.md), [security](docs/security.md), [operations](docs/ops.md)
- [Internal pricing experiment](docs/pricing-experiment.md)
- [GPU Hourly Rates](https://inferenceflow-execution.abc123xyza.chatgpt.site/gpu-hourly-rates/) — full RunPod hardware catalog, recorded hourly quotes and daily summaries; [data and methodology](docs/gpu-rates/README.md).
- [CPU pricing and history](https://inferenceflow-execution.abc123xyza.chatgpt.site/gpu-hourly-rates/#cpu-rates) — six CPU Pod families, per-vCPU rates and instance estimates; [units and availability caveats](docs/cpu-rates/README.md).
- [Hourly GitHub-hosted pricing collector](docs/compute-pricing-automation.md) — independent of the local computer; GET-only catalog access with a separate read-only key, preserved history and automatic website data updates.
- [Second real GPU report](docs/validation/2026-10-25/second-gpu-report.md): 410/410 completed, controlled worker recovery and billing audits passed; adaptive was slower than baseline, and a staging-supervision outage blocked the 1,000-request stage. Pod termination is verified; commercial readiness remains NO-GO.
- [Changelog](CHANGELOG.md) and [release notes](docs/releases/v0.2.0.md)
- [Product specification](inferenceflow_mvp_spec.md) and [implementation brief](codex_inferenceflow_prompt.md)

## Scope and launch gates

One model is enabled. The optional second model, learned throughput prediction, organization UI, and automatic invoice ingestion are outside this implementation. Reservations/idempotency/leases are consolidated into durable rows; encrypted PostgreSQL columns replace object storage.

Before limited prepaid beta, validate GPU inference/recovery, actual OIDC/Stripe/provider flows, callback TLS/egress, backups, measured margins, model licensing, and security/legal/accounting requirements. Mock results and synthetic rates do not establish GPU performance or savings.

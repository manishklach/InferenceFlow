#!/usr/bin/env bash
# Attach the GPU on this host to an existing private InferenceFlow control plane.
set -euo pipefail
cd "$(dirname "$0")/.."
die() { echo "$*" >&2; exit 1; }
[[ $# == 1 ]] || die "Usage: bash scripts/attach-gpu.sh aws|runpod"
export WORKER_PROVIDER="$1"
case "$1" in
  aws) unset PROVIDER_INSTANCE_ID WORKER_ID ;; # Worker discovers its identity via IMDSv2.
  runpod)
    : "${RUNPOD_POD_ID:?Run this on the target Runpod Pod}"
    export PROVIDER_INSTANCE_ID="$RUNPOD_POD_ID" WORKER_ID="runpod-$RUNPOD_POD_ID" ;;
  *) die "Expected aws or runpod" ;;
esac
: "${CONTROL_PLANE_URL:?Set the private HTTPS API origin}"
: "${WORKER_BOOTSTRAP_TOKEN:?Supply the control plane worker bootstrap secret}"
[[ ${#WORKER_BOOTSTRAP_TOKEN} -ge 32 ]] || die "Worker bootstrap token must have at least 32 characters"
python - <<'PY'
import os
from urllib.parse import urlsplit
url = urlsplit(os.environ["CONTROL_PLANE_URL"])
if url.scheme != "https" or not url.hostname or url.username or url.password or url.path not in ("", "/") or url.query or url.fragment:
    raise SystemExit("CONTROL_PLANE_URL must be an HTTPS origin")
PY
command -v vllm >/dev/null || die "Install vLLM in the GPU environment and put its executable on PATH"
export ENVIRONMENT=staging EXECUTION_MODE=vllm MODEL_REPO=Qwen/Qwen3-4B
export MODEL_REVISION=1cfa9a7208912126459214e8b04321603b3df60c WORKER_CAPACITY=4
export VLLM_URL=http://127.0.0.1:8000
served_model=$(python -m packages.common.identity)
curl --fail --silent --show-error --max-time 10 "${CONTROL_PLANE_URL%/}/readyz" >/dev/null
VLLM_API_KEY=$(python -c 'import secrets; print(secrets.token_urlsafe(48))')
export VLLM_API_KEY
engine_pid= worker_pid=
cleanup() {
  for pid in "$worker_pid" "$engine_pid"; do
    if [[ -n "$pid" ]]; then kill "$pid" 2>/dev/null || true; fi
  done
  wait || true
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
env -u WORKER_BOOTSTRAP_TOKEN vllm serve "$MODEL_REPO" --host 127.0.0.1 --port 8000 \
  --revision "$MODEL_REVISION" --tokenizer-revision "$MODEL_REVISION" \
  --served-model-name "$served_model" --max-model-len 10240 --max-num-seqs "$WORKER_CAPACITY" &
engine_pid=$!
deadline=$((SECONDS + 900))
until curl --fail --silent --max-time 3 "$VLLM_URL/health" >/dev/null; do
  kill -0 "$engine_pid" 2>/dev/null || die "vLLM exited during startup"
  (( SECONDS < deadline )) || die "vLLM readiness timed out"
  sleep 2
done
python -m apps.worker.main &
worker_pid=$!
wait -n "$engine_pid" "$worker_pid"
die "GPU engine or worker exited"

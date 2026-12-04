import os
from pathlib import Path
import subprocess
import tempfile
import unittest


@unittest.skipUnless(os.name == "posix", "GPU launcher uses Linux Bash")
class AttachGpuTests(unittest.TestCase):
    def test_provider_launch_and_cleanup(self):
        launcher = Path(__file__).resolve().parents[1] / "scripts/attach-gpu.sh"
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            def stub(name, body):
                target = root / name
                target.write_text("#!/bin/bash\nset -eu\n" + body)
                target.chmod(0o755)

            stub("python", """
case "${2:-}" in
  packages.common.identity) echo test-model ;;
  apps.worker.main)
    echo "$WORKER_PROVIDER:${WORKER_ID:-metadata}:${PROVIDER_INSTANCE_ID:-metadata}" > "$TRACE/worker"
    exit 17 ;;
  *) exec python3 "$@" ;;
esac
""")
            stub("vllm", """
test -z "${WORKER_BOOTSTRAP_TOKEN:-}"
test -n "$VLLM_API_KEY"
echo "$$ $*" > "$TRACE/engine"
exec sleep 30
""")
            stub("curl", """
case "${!#}" in
  https://control.example/readyz) exit 0 ;;
  http://127.0.0.1:8000/health) test -s "$TRACE/engine" ;;
  *) exit 22 ;;
esac
""")
            env = dict(os.environ, PATH=folder + ":" + os.environ["PATH"], TRACE=folder,
                       CONTROL_PLANE_URL="https://control.example", WORKER_BOOTSTRAP_TOKEN="a"*40, RUNPOD_POD_ID="pod-42")
            for provider, identity in [("aws", "aws:metadata:metadata"), ("runpod", "runpod:runpod-pod-42:pod-42")]:
                with self.subTest(provider=provider):
                    result = subprocess.run(["bash", str(launcher), provider], env=env, timeout=12)
                    self.assertEqual(result.returncode, 17)
                    self.assertEqual((root/"worker").read_text().strip(), identity)
                    pid, args = (root/"engine").read_text().split(" ", 1)
                    self.assertIn("--served-model-name test-model", args)
                    self.assertIn("--host 127.0.0.1", args)
                    self.assertFalse(Path("/proc", pid).exists())
                    (root/"engine").unlink()

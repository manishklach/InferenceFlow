import asyncio
import unittest

import httpx

from apps.worker.ec2 import ec2_identity
from packages.common.provider_discovery import active_provider
from packages.common.providers import NotConfigured


class Ec2WorkerTests(unittest.TestCase):
    def test_imdsv2_worker_identity(self):
        calls = []

        def metadata(request):
            calls.append((request.method, request.url.path))
            if request.method == "PUT":
                self.assertEqual(request.headers["X-aws-ec2-metadata-token-ttl-seconds"], "60")
                return httpx.Response(200, text="test-token")
            self.assertEqual(request.headers["X-aws-ec2-metadata-token"], "test-token")
            return httpx.Response(200, json={"region": "us-east-1", "instanceId": "i-0123456789abcdef0"})

        async def resolve():
            async with httpx.AsyncClient(base_url="http://169.254.169.254", transport=httpx.MockTransport(metadata)) as client:
                return await ec2_identity(client)

        self.assertEqual(asyncio.run(resolve()), "aws:us-east-1:i-0123456789abcdef0")
        self.assertEqual(calls, [("PUT", "/latest/api/token"), ("GET", "/latest/dynamic/instance-identity/document")])
        with self.assertRaises(NotConfigured):
            active_provider("aws").terminate_instance("i-0123456789abcdef0")

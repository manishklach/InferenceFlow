"""Identify an operator-attached EC2 worker through the instance-local IMDSv2 service."""
import re

import httpx


async def ec2_identity(client: httpx.AsyncClient) -> str:
    token = await client.put("/latest/api/token", headers={"X-aws-ec2-metadata-token-ttl-seconds": "60"})
    token.raise_for_status()
    response = await client.get("/latest/dynamic/instance-identity/document",
                                headers={"X-aws-ec2-metadata-token": token.text})
    response.raise_for_status()
    doc = response.json()
    region, instance = doc["region"], doc["instanceId"]
    if not re.fullmatch(r"[a-z0-9-]{1,40}", region) or not re.fullmatch(r"i-(?:[0-9a-f]{8}|[0-9a-f]{17})", instance):
        raise ValueError("Invalid EC2 instance identity")
    return f"aws:{region}:{instance}"

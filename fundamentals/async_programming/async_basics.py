import asyncio


async def fetch_gateway_logs():
    print("Fetching gateway logs...")
    await asyncio.sleep(2)
    print("Gateway logs received")
    return {"gateway": "HTTP 504"}


async def fetch_backend_health():
    print("Checking backend health...")
    await asyncio.sleep(3)
    print("Backend health received")
    return {"backend": "UNAVAILABLE"}


async def fetch_deployment_status():
    print("Checking deployment status...")
    await asyncio.sleep(1)
    print("Deployment status received")
    return {"deployment": "SUCCESSFUL"}


async def collect_evidence():
    results = await asyncio.gather(
        fetch_gateway_logs(),
        fetch_backend_health(),
        fetch_deployment_status()
    )

    return results


async def main():
    evidence = await collect_evidence()
    print("\nCollected evidence:", evidence)


if __name__ == "__main__":
    asyncio.run(main())
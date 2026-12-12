
import asyncio
import httpx


async def fetch_data(client: httpx.AsyncClient, url: str):
    response = await client.get(url)
    response.raise_for_status()
    return response.json()


async def collect_data():
    urls = [
        "https://jsonplaceholder.typicode.com/posts/1",
        "https://jsonplaceholder.typicode.com/users/1",
        "https://jsonplaceholder.typicode.com/todos/1",
    ]

    async with httpx.AsyncClient(timeout=10.0) as client:
        results = await asyncio.gather(
            *(fetch_data(client, url) for url in urls)
        )

    return results


async def main():
    results = await collect_data()

    for result in results:
        print(result)


if __name__ == "__main__":
    asyncio.run(main())

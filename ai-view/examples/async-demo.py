import asyncio
import time

async def query(device_id, limit):
    async with limit:
        await asyncio.sleep(0.1)
        return {'device_id': device_id, 'status': 'simulated'}

async def main():
    start = time.perf_counter()
    limit = asyncio.Semaphore(20)
    results = await asyncio.gather(*(query(i, limit) for i in range(100)))
    print(len(results), round(time.perf_counter()-start, 2))

if __name__ == '__main__':
    asyncio.run(main())

import asyncio
import random

async def charge():
    await asyncio.sleep(random.choice([0.1, 0.1, 3]))  # sometimes slow
    if random.random() < 0.3:
        raise ConnectionError("payment service down")
    return "paid"

async def charge_with_retry(attempts=3, timeout=1):
    for attempt in range(1, attempts + 1):
        try:
            return await asyncio.wait_for(charge(), timeout)
        except (TimeoutError, ConnectionError) as error:
            print(f"attempt {attempt} failed: {type(error).__name__}")
            if attempt == attempts:
                raise
            await asyncio.sleep(0.5 * 2 ** (attempt - 1))  # 0.5s, then 1s

if __name__ == "__main__":
    print(asyncio.run(charge_with_retry()))

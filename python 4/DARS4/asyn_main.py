import asyncio, datetime

async def salomlashish():
    print("salom")
    await asyncio.sleep(2)
    print("Xayr")

async def main():
    result = await asyncio.gather(
        salomlashish(),
        salomlashish(),
        salomlashish(),
        salomlashish(),
        salomlashish()
    )

start = datetime.datetime.now()
asyncio.run(main())
end = datetime.datetime.now()
print(end - start)
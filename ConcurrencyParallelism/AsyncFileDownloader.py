import asyncio

async def download(dataset):
    print(f"Downloading {dataset}...")
    await asyncio.sleep(2)  # simulate delay
    print(f"{dataset} downloaded.")

async def main():
    tasks = [download(d) for d in ["dataset1", "dataset2", "dataset3"]]
    await asyncio.gather(*tasks)
    print("All downloads complete.")

asyncio.run(main())

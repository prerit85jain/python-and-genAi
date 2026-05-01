import multiprocessing
import time

def process_file(file):
    time.sleep(1)  # simulate work
    return f"Processed {file}"

if __name__ == "__main__":
    files = ["file1", "file2", "file3"]
    with multiprocessing.Pool() as pool:
        results = pool.map(process_file, files)
    for r in results:
        print(r)

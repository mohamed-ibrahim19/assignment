
import threading
import time

semaphore = threading.Semaphore(2)

def worker(i):
    print(f"Worker {i} waiting...")
    with semaphore:
        print(f"Worker {i} entered")
        time.sleep(2)
        print(f"Worker {i} exited")

def main():
    threads = []
    for i in range(5):
        t = threading.Thread(target=worker, args=(i,))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    print("All workers finished.")

if __name__ == "__main__":
    main()


import threading
import time

def print_numbers(name, delay):
    for i in range(1, 6):
        time.sleep(delay)
        print(f"{name} -> {i}")

def main():
    t1 = threading.Thread(target=print_numbers, args=("Thread 1", 0.5))
    t2 = threading.Thread(target=print_numbers, args=("Thread 2", 1))
    print("Starting threads...")
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    print("All threads finished.")

if __name__ == "__main__":
    main()

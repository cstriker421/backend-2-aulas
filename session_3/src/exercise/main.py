import threading
import time


def print_numbers():
    """Print numbers 0–4, one per second."""
    for i in range(5):
        print(f"[numbers] {i}")
        time.sleep(1)


def print_letters():
    """Print letters A–E, one per second."""
    for char in "ABCDE":
        print(f"[letters] {char}")
        time.sleep(1)


if __name__ == "__main__":
    t1 = threading.Thread(target=print_numbers, name="NumbersThread")
    t2 = threading.Thread(target=print_letters, name="LettersThread")

    print("Starting both threads...\n")
    t1.start()
    t2.start()

    # Blocks main thread until both are done
    t1.join()
    t2.join()

    print("\nBoth threads finished.")
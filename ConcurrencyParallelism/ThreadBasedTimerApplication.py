import threading
import time

def status_message(interval):
    while True:
        print("System alive...")
        time.sleep(interval)

# Example usage
t = threading.Thread(target=status_message, args=(2,), daemon=True)
t.start()

# Keep main thread alive for demo
time.sleep(6)

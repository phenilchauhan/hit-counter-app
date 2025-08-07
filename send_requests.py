import requests
import threading
import time

# Configuration
url = "http://localhost:5000/update"  # Node.js endpoint
total_requests_per_batch = 10000      # Send 10,000 requests
threads_count = 50                    # Number of threads
requests_per_thread = total_requests_per_batch // threads_count


def send_requests(batch_id):
    for i in range(requests_per_thread):
        try:
            requests.post(url)
        except Exception as e:
            print(f"[Thread {batch_id}] Error: {e}")


while True:
    print(f"\n🚀 Starting new batch of {total_requests_per_batch} requests using {threads_count} threads...")

    start_time = time.time()
    threads = []

    # Launch threads
    for t_id in range(threads_count):
        t = threading.Thread(target=send_requests, args=(t_id,))
        t.start()
        threads.append(t)

    # Wait for all threads to complete
    for t in threads:
        t.join()

    elapsed = round(time.time() - start_time, 2)
    print(f"✅ Batch completed in {elapsed} seconds.")

    print("⏸️ Waiting 5 seconds before next batch...\n")
    time.sleep(5)

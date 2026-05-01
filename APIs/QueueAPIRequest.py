import queue, threading, time

def process_request(q):
    while not q.empty():
        req = q.get()
        print("Processed:", req)
        time.sleep(1)
        q.task_done()

q = queue.Queue()
for req in ["Req1", "Req2", "Req3"]:
    q.put(req)

t = threading.Thread(target=process_request, args=(q,))
t.start()
t.join()

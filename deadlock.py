import threading
import time

resource_1 = threading.Lock()
resource_2 = threading.Lock()

def thread_1():
    with resource_1:
        print("thread 1 acquires resource 1")
        time.sleep(1)
        print("thread 1 is waiting for resource 2")
    with resource_2:
        print("thread 1 acquires resource 2 completed")

def thread_2():
    with resource_2:
        print("thread 2 acquires resource 2")
        time.sleep(1)
        print("thread 2 is waiting for resource 1")
        with resource_1:
            print("thread  2 acquires resource 1 completed")

a = threading.Thread(target=thread_1)
b = threading.Thread(target=thread_2)

a.start()
b.start()

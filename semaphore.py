import threading
import time

receptionist = threading.Semaphore(1)

def enter_examination(n):
    print(f"patient {n} is waiting for his turn")
    receptionist.acquire()
    print(f"patient {n} is in the examination room")
    time.sleep(2)
    print(f"patient {n} has quitted the examination room")
    receptionist.release()

patients = []
for i in range(10):
    patient = threading.Thread(target=enter_examination,args=(i,))
    patients.append(patient)
    patient.start()

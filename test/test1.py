import threading
import time


def worker():
    print('i am thread')
    t = threading.current_thread()
    time.sleep(8)
    print(t.getName())

new_t = threading.Thread(target=worker, name='feige_thread')
new_t.start()


t = threading.current_thread()
print(t.getName())


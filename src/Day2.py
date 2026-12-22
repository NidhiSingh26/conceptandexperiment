# import time

# def task(name):
#     print(f"{name} started")
#     time.sleep(2)
#     print(f"{name} completed")

# task("A")
# task("B")
# task("C")

#------------------------------------------------------

# concurrency 
# import threading
# import time

# def task(name):
#     print(f"{name} started")
#     time.sleep(2)
#     print(f"{name} completed")

# threads = []

# for name in ["A", "B", "C"]:
#     thread = threading.Thread(
#         target=task,
#         args=(name,)
#     )

#     threads.append(thread)
#     thread.start()

# for thread in threads:
#     thread.join()

#------------------------------------------------------

# import threading

# votes = 10

# barrier = threading.Barrier(2)

# def cast_vote():
#     global votes

#     # Read shared state
#     old_value = votes

#     # Wait until both threads have read
#     barrier.wait()

#     # Modify and write
#     votes = old_value + 1

# thread1 = threading.Thread(target=cast_vote)
# thread2 = threading.Thread(target=cast_vote)

# thread1.start()
# thread2.start()

# thread1.join()
# thread2.join()

# print("Expected votes:", 12)
# print("Actual votes:", votes)

#------------------------------------------------------

# import threading

# votes = 10

# lock = threading.Lock()
# barrier = threading.Barrier(2)

# def cast_vote():
#     global votes

#     barrier.wait()

#     with lock:
#         old_value = votes
#         new_value = old_value + 1
#         votes = new_value

# thread1 = threading.Thread(target=cast_vote)
# thread2 = threading.Thread(target=cast_vote)

# thread1.start()
# thread2.start()

# thread1.join()
# thread2.join()

# print("Expected votes:", 12)
# print("Actual votes:", votes)


#------------------------------------------------------
# Exercise
# ticket 10
# customer 20
# 10 s
# 10 f
# 0 remaining 


import threading
import time

ticket = 10
successful = 0
unsuccessful = 0
latencies = []

lock = threading.Lock()

def distribute_ticket():

    global ticket, successful, unsuccessful

    t_start = time.perf_counter()
    with lock:
        if ticket > 0:
            ticket -= 1
            successful += 1
        else:
            unsuccessful += 1
        t_end = time.perf_counter()
        latencies.append(t_end - t_start)

threads = []
total_start = time.perf_counter()

#t_start = time.perf_counter()
for i in range(20):
    t = threading.Thread(target=distribute_ticket)
    threads.append(t)
    t.start()

for t in threads:
    t.join()
#end = time.perf_counter()


total_end = time.perf_counter()

print(f"latencies: {total_end - total_start:.6f} seconds")
print("Successful ticket:", successful)
print("Unsuccessful ticket:", unsuccessful)
print("Remaining ticket:", ticket)
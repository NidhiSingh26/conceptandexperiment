# 
# notes explain concurrency, race conditions, and how to safely manage shared resources using locks in software systems.

# 1. The Core Problem: Race Conditions

# • Overbooking Example: When Alice and Bob try to book the last available seat at the exact same time, both check the database simultaneously and see 1 seat available. Both proceed to book it, leaving available_seats = -1.
# • Lost Update Example: Two threads read votes = 10 at the same time. Both add 1 and write 11 back to the shared counter, resulting in a lost vote (11 instead of 12).
# • Key Takeaway: A successful request response does not guarantee that the underlying data remained accurate.

# 2. Execution Models

# • Sequential: Tasks run one after another (Task A finishes before Task B starts).
# • Concurrency: Dealing with multiple tasks at once by interleaving their execution (e.g., using Python's threading module so tasks take turns during wait times).
# • Parallelism: Executing multiple tasks at the exact same time across separate CPU cores.

# 3. Fixing Race Conditions with Locks

# • Critical Section: The specific block of code that reads, modifies, and writes shared data.
# • Mutual Exclusion (threading.Lock): Wrapping the critical section in a lock ensures only one thread can access the shared resource at a time. Thread B must wait until Thread A finishes updating the value and releases the lock, ensuring the final vote count accurately reaches 12.

# 4. Scaling & Distributed Systems

# • Matching Scope: The scope of your synchronization must match the scope of the shared resource.
# • Distributed Pitfall: Using local, in-memory locks (Lock A on Server A, Lock B on Server B) will fail if multiple servers behind a load balancer are modifying the same central database.

# 5. Common Pitfalls of Locking


# Problem	Explanation
# Lock contention	Multiple threads compete for the same lock at once.
# Deadlock	Participants wait indefinitely for one another to release locks.
# Starvation	A participant repeatedly fails to get access to a resource.
# Performance degradation	Excessive locking slows down the system by reducing concurrency.
# Scalability limitations	A heavily contended lock acts as a bottleneck as traffic grows.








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
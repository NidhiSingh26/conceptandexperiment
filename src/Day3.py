# import threading

# votes = 0

# lock = threading.Lock()

# def cast_vote():
#     global votes

#     with lock:
#         votes += 1

#     return "Vote successful"

with open("votes.txt", "w") as file:
    file.write("100")

with open("votes.txt", "r") as file:
    votes = int(file.read())

print(votes)
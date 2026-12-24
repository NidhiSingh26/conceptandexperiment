# votes = 0

# def cast_vote():
#     global votes
#     votes += 1

# # cast_vote()
# # cast_vote()
# # cast_vote()

# print(votes)


import os

def save_vote(vote_id):
    with open("votes.log", "a") as file:
        file.write(f"{vote_id}\n")

        file.flush()

        os.fsync(file.fileno())

    return "Vote successful"
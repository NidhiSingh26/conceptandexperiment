import os

FILE_NAME = "votes.txt"

def load_votes():
    if not os.path.exists(FILE_NAME):
        return 0

    with open(FILE_NAME, "r") as file:
        return int(file.read())

def save_votes(votes):
    with open(FILE_NAME, "w") as file:
        file.write(str(votes))

votes = load_votes()

votes += 1

save_votes(votes)

print("Total votes:", votes)
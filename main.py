import random
import art
import game_data

database = game_data.data
count = 0
flag1 = 1
flag2 = 1
celebrities = []

while True:

    print(art.logo)

    if count != 0:
        print(f"You're right! Current score {count}")

    if flag1 ==1:
        A = random.randint(0,49)
    followers_A = database[A]["follower_count"]

    print(f"Compare A: {database[A]["name"]}, {database[A]["description"]}, from {database[A]["country"]}.")

    print(art.vs)

    if flag2 == 1:
        B = random.randint(0,49)
    followers_B = database[B]["follower_count"]

    print(f"Compare B: {database[B]["name"]}, {database[B]["description"]}, from {database[B]["country"]}.")

    decision = input("Who has more followers? Type 'A' or 'B': ")

    if decision=="A":
        if followers_A > followers_B:
            flag1 = 0
            count += 1
            print("\n"*20)
        else:
            print("\n"*20)
            print(art.logo)
            print(f"Sorry, that's wrong. Final score: {count}.")
            break
    else:
        if followers_B > followers_A:
            flag2 = 0
            count += 1
            print("\n"*20)
        else:
            print("\n"*20)
            print(art.logo)
            print(f"Sorry, that's wrong. Final score: {count}.")
            break

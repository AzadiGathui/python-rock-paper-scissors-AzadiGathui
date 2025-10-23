#let's assign some variables
rounds = 3
user_wins = 0
comp_wins = 0

#announcing the winner
def announce_winner():
    if user_wins > comp_wins:
        print("Congrats! You win!")
    elif comp_wins > user_wins:
        print("Boo! Comp wins.")
    else: print("It's a tie. Try again next time.")

#the actual game
import random
while rounds > 0:
    user_choice = input("r for rock, p for paper or s for scissors")
    print(f"you chose {user_choice}")

    comp_choice = random.choice(["r", "p", "s"])
    print(f"comp chose {comp_choice}")

#how to check who won the round
    if (user_choice == "r" and comp_choice == "s") or (user_choice == "s" and comp_choice == "p") or (user_choice == "p" and comp_choice == "r"):
        print("you won this round")
        user_wins = user_wins + 1
    elif (comp_choice == "r" and user_choice == "s") or (comp_choice == "s" and user_choice == "p") or (comp_choice == "p" and user_choice == "r"):
        print("comp won this round")
        comp_wins = comp_wins + 1
    else: print("it's a tie!")

    print(f"SCORES: you {user_wins}:{comp_wins} comp")
    print(f"----------------------{rounds - 1} rounds to go")
    rounds = rounds - 1

announce_winner()
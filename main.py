import Bots
import TheGame
from itertools import product
import ProprietyTests as pt
import ExperimentsAndStatistics as eas


if __name__ == "__main__":
    print("Welcome to project Entropy Mastermind Solver.")
    print("Here you can find several key actions.")
    print("Enter 1 to play the game and try to crack the key yourself.")
    print("Enter 2 to activate a bot that attempts to guess your code.")
    print("Enter 3 to view the bot's technical calculation for a specific piece of code; no interaction with you is required—simply input the key, and the bot will automatically solve the problem and rank itself.")
    print("Enter 4 to initiate an operation that calculates the average number of moves the bot makes across all possible keys (a very long process!!!).")
    choice = pt.main_menu_tests()
    if choice == 1:
        TheGame.player()
    elif choice == 2:
        Bots.fast_VS_Human()
    elif choice == 3:
        key = pt.password_tests()
        Bots.fast_solver(key)
    elif choice == 4:
        print("Enter the key size as input")
        length_key = int(input())
        print("Enter the maximum possible number for the keys as input")
        max_num = int(input())
        print("Enter the size of the test set as input. Enter 0 to set the size to the total number of all possible keys.")
        test_group_size = int(input())
        average, Trials = eas.computing_average_guesses(length_key=length_key, max_num=max_num, test_group_size=test_group_size)
        print(f"Average Moves # {average}")

        trials_distribution = []

        for i in range(len(Trials)):
            while len(Trials[i]) >= len(trials_distribution):
                trials_distribution.append(0)
            trials_distribution[len(Trials[i])] += 1
        trials_distribution.append(0)

        for i in range(1, len(trials_distribution)):
            print(f"The bot solved it in {i} moves # {trials_distribution[i]} times.")



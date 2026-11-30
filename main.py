import Bots
import TheGame
from itertools import product
import ProprietyTests as pt


def computing_average_guesses():
    """
    Calculates the average number of moves for all possible keys.
    :return:Average number of attempts. And a list of all attempts for all possible keys.
    """
    Trials = []
    all_Trials = []
    average_attempts = 0

    all_password = [list(item) for item in product(range(1, 7), repeat=4)]

    for key in all_password:
        Trials = Bots.solver(key)
        all_Trials.append(Trials)
        average_attempts += len(Trials)

    average_attempts = average_attempts / len(all_password)

    return average_attempts, all_Trials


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
        Bots.VS_Human()
    elif choice == 3:
        key = pt.password_tests()
        Bots.solver(key)
    elif choice == 4:
        computing_average_guesses()

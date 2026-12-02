import Bots as bo
from itertools import product
import random
import TheGame as tg
import InformationFunctions as IF


def computing_average_guesses(length_key=4, max_num=6, test_group_size=0):
    """
    Calculates the average number of moves for all possible keys.
    :param length_key: Key array size
    :param max_num: The largest number that can fit into the key
    :param test_group_size: The size of the chunk set for very long calculations (zero means calculate all possible passwords).
    :return:Average number of guesses, and statistics on how many steps it took the computer to figure out the password.
    """
    all_Trials = []
    average_attempts = 0

    all_password = [list(item) for item in product(range(1, max_num + 1), repeat=length_key)]

    if test_group_size != 0 and test_group_size < len(all_password):
        randomly_selected_locations = [i for i in range(len(all_password))]
        random.shuffle(randomly_selected_locations)
        sample = []
        for i in range(test_group_size):
            sample.append(all_password[randomly_selected_locations[i]])
    else:
        sample = all_password

    optimal_opening = optimal_opening_guess(length_key, max_num)[0]

    for key in sample:
        Trials = bo.fast_solver(key, max_num, optimal_opening)
        all_Trials.append(Trials)
        average_attempts += len(Trials)

    average_attempts = average_attempts / len(sample)

    return average_attempts, all_Trials


def optimal_opening_guess(length_key, max_num):
    """
    Calculates the most optimal opening for an initial state
    :param length_key: Key array size
    :param max_num: The largest number that can fit into the key
    :return:The best guess, and an entropy-based comparison list for every other guess
    """
    all_password = [list(item) for item in product(range(1, max_num + 1), repeat=length_key)]
    all_feedback = bo.feedback_generator(length_key)

    entropy_guess_list, entropy_list = entropy_calculator_for_specific_queue(all_password, all_feedback)

    best_password_index = entropy_list.index(max(entropy_list))
    optimal_opening = all_password[best_password_index]

    sorted_entropy_guess_list = sorted(entropy_guess_list, key=lambda item: item[1], reverse=True)
    return optimal_opening, sorted_entropy_guess_list


def guess_entropy(all_passwords, all_feedbacks, guess):
    """
    Entropy calculator for a single guess.
    :param all_passwords: List of possible passwords
    :param all_feedbacks: List of possible feedback
    :param guess: The guess is that they are calculating the entropy.
    :return:The frequency of occurrence of each piece of feedback for all possible passwords.
            And the entropy of all possible passwords.
    """
    feedback_frequency = [0 for _ in range(len(all_feedbacks))]

    feedback_index = {tuple(feedback): i
                      for i, feedback in enumerate(all_feedbacks)}

    for k in range(len(all_passwords)):
        Score = tg.feedback(all_passwords[k], guess)
        feedback_frequency[feedback_index[tuple(Score)]] += 1

    guess_entropy = IF.entropy(IF.probability_from_arr(feedback_frequency))

    return guess_entropy


def entropy_calculator_for_specific_queue(all_passwords, all_feedbacks):
    """
    Calculate the best guess for a set of codes, and the entropy associated with each one.
    :param all_passwords: List of possible passwords
    :param all_feedbacks: List of possible feedback
    :return:The optimal guess, a list of the entropy for each guess
    """
    guess_entropy_list = []
    entropy_list = []
    for guess in all_passwords:
        entropy = guess_entropy(all_passwords, all_feedbacks, guess)
        entropy_for_each_guess = (guess, entropy)
        guess_entropy_list.append(entropy_for_each_guess)
        entropy_list.append(entropy)

    return guess_entropy_list, entropy_list

import InformationFunctions as IF
from OneTrial import OneTrial
import TheGame as TG
import ProprietyTests as PT
from itertools import product
import random


def feedback_generator(code_length):
    """
    Retrieves all feedback for code of a specific length
    :param code_length: The length of the code for which all possible configurations are to be generated.
    :return: All possible feedback
    """
    all_feedback = []

    for sun in range(code_length + 1):
        for i in range(sun + 1):
            all_feedback.append((i, sun - i))

    return all_feedback


def password_feedback_frequency_and_entropy(all_passwords, all_feedbacks):
    """
    Calculates the frequency of feedback occurrences for each possible guess.
    :param all_passwords: List of possible passwords
    :param all_feedbacks: List of possible feedback
    :return:The frequency of occurrence of each piece of feedback for all possible passwords.
            And the entropy of all possible passwords.
    """
    feedback_frequency = [0 for _ in range(len(all_feedbacks))]
    password_entropy = [0 for _ in range(len(all_passwords))]
    password_feedback_frequency = [[] for _ in range(len(all_passwords))]

    feedback_index = {tuple(feedback): i
                      for i, feedback in enumerate(all_feedbacks)}

    for p in range(len(all_passwords)):
        for k in range(len(all_passwords)):
            Score = TG.feedback(all_passwords[k], all_passwords[p])
            feedback_frequency[feedback_index[tuple(Score)]] += 1

        password_feedback_frequency[p] = feedback_frequency

        password_entropy[p] = IF.entropy(IF.probability_from_arr(feedback_frequency))
        feedback_frequency = [0 for _ in range(len(all_feedbacks))]

    return password_feedback_frequency, password_entropy


def password_filtering(all_password, password, feedback):
    """
    Filters a list of passwords based on a specific guess and its corresponding feedback, removing all passwords from the list that do not yield the same feedback for that specific guess.
    :param all_password: List of all guesses
    :param password: The specific guess
    :param feedback: The feedback regarding that password
    :return: Filtered list
    """
    surviving_password = []
    for i in range(len(all_password)):
        if feedback == TG.feedback(all_password[i], password):
            surviving_password.append(all_password[i])
    return surviving_password


def solver(arr_key, max_num=6):
    """
    A function that plays mastermind. It uses entropy to maximize information gain in each round, aiming to solve the puzzle within a small number of guesses.
    :param arr_key: The key that the function is trying to guess
    :param max_num: The maximum possible value for the code (in the classic version, it is 6)
    :return: All the trials, A "OneTrials" List
    """
    best_password_index = 0
    is_success = False
    num_trials = 0
    Trials = []
    length_key = len(arr_key)

    all_password = [list(item) for item in product(range(1, max_num + 1), repeat=length_key)]

    all_feedback = feedback_generator(length_key)

    all_feedback.reverse()

    while not is_success:
        num_trials += 1
        print(f'Possibilities: {len(all_password)}')

        password_feedback_frequency, password_entropy = password_feedback_frequency_and_entropy(all_password, all_feedback)

        best_password_index = password_entropy.index(max(password_entropy))

        oneTrial = OneTrial(len(all_password), num_trials, all_password[best_password_index], TG.feedback(arr_key, all_password[best_password_index]))
        Trials.append(oneTrial)
        print(oneTrial)

        is_success = TG.feedback(arr_key, all_password[best_password_index]) == (length_key, 0)

        surviving_password = password_filtering(all_password,
                                                all_password[best_password_index],
                                                TG.feedback(arr_key, all_password[best_password_index]))

        all_password = surviving_password

    return Trials


def VS_Human():
    """
    It allows a human to choose a key in their mind and provide the computer only with feedback regarding it, while the computer attempts to guess the password.
    :return: All the trials, A "OneTrials" List
    """
    best_password_index = 0
    is_finish = False
    num_trials = 0
    Trials = []

    all_password = [list(item) for item in product(range(1, 7), repeat=4)]

    all_feedback = feedback_generator(4)

    all_feedback.reverse()

    while not is_finish:
        num_trials += 1
        print(f'Possibilities: {len(all_password)}')

        surviving_password = []

        password_feedback_frequency, password_entropy = password_feedback_frequency_and_entropy(all_password, all_feedback)

        best_password_index = password_entropy.index(max(password_entropy))
        print(f'Trial # {num_trials}')
        print(all_password[best_password_index])
        feedback = PT.feedback_tests()

        oneTrial = OneTrial(len(all_password), num_trials, all_password[best_password_index], feedback)
        Trials.append(oneTrial)

        is_finish = feedback == (4, 0)

        surviving_password = password_filtering(all_password,
                                                all_password[best_password_index],
                                                feedback)

        all_password = surviving_password

        if len(all_password) == 0:
            print(f'you a cheater!!!')
            is_finish = True

    return Trials


def fast_solver(arr_key, max_num=6, opening_guess=[1, 2, 3, 4]):
    """
    Just like the standard solver, except that it already knows the first guess is [1, 2, 3, 4]; it makes this same guess every single time, which makes it faster.
    :param arr_key: The key that the function is trying to guess
    :param max_num: The maximum number that can be in the code
    :param opening_guess: First guess; to save time, the first guess is received from an external source.
    :return: All the trials, A "OneTrials" List
    """
    best_password_index = 0
    num_trials = 1
    Trials = []

    length_key = len(arr_key)

    all_password = [list(item) for item in product(range(1, max_num + 1), repeat=length_key)]

    all_feedback = feedback_generator(length_key)

    oneTrial = OneTrial(len(all_password), num_trials, opening_guess, TG.feedback(arr_key, opening_guess))
    Trials.append(oneTrial)
    print(oneTrial)

    is_success = TG.feedback(arr_key, opening_guess) == (length_key, 0)

    surviving_password = password_filtering(all_password,
                                            opening_guess,
                                            TG.feedback(arr_key, opening_guess))

    all_password = surviving_password

    while not is_success:
        num_trials += 1
        print(f'Possibilities: {len(all_password)}')

        password_feedback_frequency, password_entropy = password_feedback_frequency_and_entropy(all_password, all_feedback)

        best_password_index = password_entropy.index(max(password_entropy))

        oneTrial = OneTrial(len(all_password), num_trials, all_password[best_password_index], TG.feedback(arr_key, all_password[best_password_index]))
        Trials.append(oneTrial)
        print(oneTrial)

        is_success = TG.feedback(arr_key, all_password[best_password_index]) == (length_key, 0)

        surviving_password = password_filtering(all_password,
                                                all_password[best_password_index],
                                                TG.feedback(arr_key, all_password[best_password_index]))

        all_password = surviving_password

    return Trials


def fast_VS_Human():
    """
    It allows a human to choose a key in their mind and provide the computer only with feedback regarding it, while the computer attempts to guess the password.
    :return: All the trials, A "OneTrials" List
    """

    num_trials = 1
    Trials = []

    all_password = [list(item) for item in product(range(1, 7), repeat=4)]

    all_feedback = feedback_generator(4)

    first_guess = random.sample(range(1, 7), 4)

    print(f'Possibilities: {len(all_password)}')
    print(f'Trial # {num_trials}')
    print(first_guess)
    feedback = PT.feedback_tests()

    oneTrial = OneTrial(len(all_password), num_trials, first_guess, feedback)
    Trials.append(oneTrial)

    is_finish = feedback == (4, 0)

    surviving_password = password_filtering(all_password,
                                            first_guess,
                                            feedback)

    all_password = surviving_password

    while not is_finish:
        num_trials += 1
        print(f'Possibilities: {len(all_password)}')

        password_feedback_frequency, password_entropy = password_feedback_frequency_and_entropy(all_password, all_feedback)

        best_password_index = password_entropy.index(max(password_entropy))
        print(f'Trial # {num_trials}')
        print(all_password[best_password_index])
        feedback = PT.feedback_tests()

        oneTrial = OneTrial(len(all_password), num_trials, all_password[best_password_index], feedback)
        Trials.append(oneTrial)

        is_finish = feedback == (4, 0)

        surviving_password = password_filtering(all_password,
                                                all_password[best_password_index],
                                                feedback)

        all_password = surviving_password

        if len(all_password) == 0:
            print(f'you a cheater!!!')
            is_finish = True

    return Trials

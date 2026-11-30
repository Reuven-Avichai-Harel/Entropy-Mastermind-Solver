import random
import ProprietyTests as PT


def feedback(key, guess):
    """
    Scores the player according to the game's scoring system mastermind
    :param key: The Correct Password
    :param guess: Guess for the password
    :return:Feedback (Bulls, Cows).
    """
    bulls = 0
    cows = 0
    s_copy = list(key)
    g_copy = list(guess)

    # Counts Bulls and removes them from the list
    for i in range(len(s_copy)):
        if s_copy[i] == g_copy[i]:
            bulls += 1
            s_copy[i] = None
            g_copy[i] = None

    # Counts Cows and removes them from the list
    for i in range(len(g_copy)):
        if g_copy[i] is not None:
            if g_copy[i] in s_copy:
                cows += 1

                idx = s_copy.index(g_copy[i])
                s_copy[idx] = None

    feedback = (bulls, cows)
    return feedback


def player():
    """
    Allows the player to play mastermind, and the function selects a code and assigns a score to it.
    :return:
    """
    arr_key = [random.randint(1, 6) for _ in range(4)]
    Trials = 0
    arr_password = [0 for _ in range(4)]

    while arr_key != arr_password:
        print(f'Enter password')
        arr_password = PT.password_tests()
        Trials += 1
        print(f'Trials #{Trials}')
        print(feedback(arr_key, arr_password))
        print('===============')


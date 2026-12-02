# Checks if password input is possible
def password_tests():
    print(f'Invalid a password (4 numbers between 1 and 6)')
    while True:
        password = input()
        if len(password) == 4 and all(num in ['1', '2', '3', '4', '5', '6'] for num in password):
            return [int(password[i]) for i in range(4)]
        print(f'Invalid input')


# Checks whether the feedback input is possible
def feedback_tests(key_length=4):
    print("Invalid feedback. The first number represents a 'bull' (correct position), and the second represents a 'cow' (correct value in the wrong position).")
    while True:
        print("Enter the number of 'bull' as input")
        bull = input()
        print("Enter the number of 'cow' as input")
        cow = input()
        if int(bull) + int(cow) <= key_length:
            ret_feedback = (int(bull), int(cow))
            return ret_feedback
        print(f'Invalid input')


def main_menu_tests():
    while True:
        choice = int(input())
        if choice == 1 or choice == 2 or choice == 3 or choice == 4:
            return choice
        print(f'Invalid input')

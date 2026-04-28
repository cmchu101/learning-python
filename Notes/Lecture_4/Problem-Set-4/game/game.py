import random, sys

# Gets level input, then checks to see if user guesses are correct, exits upon correct entry.
def main():
    while True:
        try:
            level = int(input('Level: '))
        except ValueError:
            continue

        if level > 0:
            correct_guess = random.randrange(level)
            check_guess(correct_guess, level)
            break
        continue

def check_guess(correct_guess, level):
    while True:
        try:
            user_guess = int(input('Guess: '))
        except ValueError:
            continue
        if user_guess <= 0:
            continue
        elif correct_guess == user_guess:
            print('Just right!')
            sys.exit()
        elif correct_guess > user_guess:
            print('Too small!')
        elif correct_guess < user_guess:
            print('Too large!')

if __name__ == '__main__':
    main()
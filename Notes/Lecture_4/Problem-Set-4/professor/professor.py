import random

# Simple quiz maker for number sums, has 3 levels where level 1 is single-digit sum questions, 2 double, 3 triple. 
# 3 attempts per question.

def main():
    ...
    questions = 0
    score = 0
    correct_level = get_level()
    
    while questions < 10:
        x, y = generate_integer(correct_level), generate_integer(correct_level)
        answer = x + y
        
        attempts = 0
        while True:
            try:
                user_input = int(input(f'{x} + {y} = '))
            except ValueError:
                continue
            if user_input != answer and attempts < 2:
                print('EEE')
                attempts += 1
                continue
            elif (user_input != answer) and (attempts == 2):
                print('EEE')
                print(f'{x} + {y} = {answer}')
                questions += 1
                break
            elif user_input == answer:
                score += 1
                questions += 1
                break
            else:
                questions += 1
                break

    print('Score:', score)

def get_level():
    while True:
        try:
            user_input = int(input('Level: '))
        except ValueError:
            continue
        if 1 <= user_input <= 3:
            return user_input

def generate_integer(correct_level):
    ...
    if correct_level == 1:
        return random.randint(0, 9)
    elif correct_level == 2:
        return random.randint(10, 99)
    elif correct_level == 3:
        return random.randint(100, 999)
    
if __name__ == "__main__":
    main()
    
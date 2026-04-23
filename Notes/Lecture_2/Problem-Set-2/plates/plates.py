def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(s):
    return all([starts_with_two_letters(s), between_two_and_six(s),
               no_letters_after_digits(s), first_num_not_zero(s),
               no_punctuation(s)])

def starts_with_two_letters(s):
    return s[0:2].isalpha()

def between_two_and_six(s):
    return 2 <= len(s) <= 6

def no_letters_after_digits(s):
    for i, j in enumerate(s):
        if  i+1 < len(s) and j.isdigit() and s[i+1].isalpha():
            return False
    return True

def first_num_not_zero(s):
    for i, j in enumerate(s):
        if i > 0 and j == '0' and s[i-1].isalpha():
            return False
    return True

def no_punctuation(s):
    return s.isalnum()

main()
def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(s):
    # Check for whether whether the input is the correct size/no punction
    # and the first 2 characters are alphabetic
    if not 2 <= len(s) <= 6 or not s[0:1].isalpha():
        return False
    # Check to make sure no punctuations
    elif not s.isalnum():
        return False
    count = 0
    # Iterating the string to catch spec cases
    for char in s:
        # First digit that appears in the string cannot be 0, checks for that
        if char == '0' and s[count-1].isalpha():
            return False
        # Checks to ensure there are no letter/digits/letters
        # If coming across a digit, looks at the next spot to ensure it isnt a letter
        elif char.isdigit() and s[count+1].isalpha():
            return False
        # needed to ensure previous check doesn't go out of bounds
        elif count == len(s)-2:
            break
        count += 1
    return True
main()

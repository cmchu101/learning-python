# takes user input, stores vowel omissions
user = input('Input: ').strip()
omit = ['a', 'e', 'i', 'o', 'u']

# Output, if letter is a vowel do not print
print('Output: ', end='')
for letter in user:
    if letter.lower() not in omit:
        print(letter, end='')
print()
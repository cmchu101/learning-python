# Gets user input
name = input('camelCase: ').strip()

# Leads print to console with snake_case: 
print('snake_case: ', end='')

# Checks each letter, if letter is uppercase, add _ before it and print.
# If not, print the letter. All without \n for spec formatting.
for letter in name:
    if letter.isupper():
        print('_'+letter.lower(), end='')
    else:
        print(letter, end='')
print()
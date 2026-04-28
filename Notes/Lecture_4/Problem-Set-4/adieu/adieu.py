import inflect

# Gets names in a list, then utilizes inflect to join and print names in correct format for spec
def main():
    p = inflect.engine()
    name_list = []

    while True:
        try:
            user = input('Name: ')
        except EOFError:
            print()
            break
        if user == '':
            break
        name_list.append(user)
    print('Adieu, adieu, to '+p.join(name_list))

if __name__ == '__main__':
    main()
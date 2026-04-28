def main():
    menu = {
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
    }

    menu_check(menu, 'Item: ')

def menu_check(menu, prompt):
    total = 0

    while True:
        try:
            purchase = input(prompt).lower().title()
            if purchase == '':
                return
            elif purchase in menu:
                total += float(menu[purchase])
                print(f'${total:.2f}')
        except KeyError:
            continue
        except EOFError:
            break
        



main()
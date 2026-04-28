def main():
    fuel = get_fraction('Fraction: ')
    fuel_check(fuel)

def get_fraction(prompt):
    while True:
        try:
            fraction = input(prompt).split('/')
            check = int(fraction[0])/int(fraction[1])
            if 0 <= check <= 1:
                return check
        except (ValueError, ZeroDivisionError):
            pass

def fuel_check(fuel):
    if fuel <= .01:
        print('E')
    elif fuel >= .99:
        print('F')
    elif .01 < fuel < .99:
        print(f'{fuel:.0%}')

main()
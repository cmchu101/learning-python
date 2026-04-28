def main():
    groceries = get_groceries()
    print_groceries(groceries)

def get_groceries():
    groceries = {}
    while True:
        try:
            item = input().upper()
            groceries[item] += 1
        except KeyError:
            groceries[item] = 1
        except EOFError:
            return groceries

def print_groceries(groceries):
    for key, value in sorted(groceries.items()):
        print(f"{value} {key}")

main()
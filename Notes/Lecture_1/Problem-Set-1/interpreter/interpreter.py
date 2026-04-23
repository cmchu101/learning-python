x, y, z = input('Expression: ').strip().split(" ")
x, z = int(x), int(z)
if y == '+':
    print(float(x+z))
elif y == '-':
    print(float(x-z))
elif y == '*':
    print(float(x*z))
elif y == '/':
    print(float(x/z))

import sys, random
from pyfiglet import Figlet

# Pyfiglet problem, assigns font or randomizes and prints pyfigleted user input
def main():
    figlet = Figlet()
    available_fonts = figlet.getFonts()
    accepted_format = ['-f', '--font']
    
    if len(sys.argv) == 2:
        sys.exit('Invalid usage')
    elif len(sys.argv) == 3 and (sys.argv[1] not in accepted_format or sys.argv[2] not in available_fonts):
        sys.exit('Invalid usage')

        user = input('Input: ').strip()
        if user == '':
            sys.exit()
        elif len(sys.argv) == 1:
            figlet.setFont(font=random.choice(available_fonts))
            print(figlet.renderText(user))
        elif len(sys.argv) == 3 and sys.argv[2] in available_fonts:
            figlet.setFont(font=sys.argv[2])
            print(figlet.renderText(user))
        else:
            sys.exit('Invalid usage')
main()
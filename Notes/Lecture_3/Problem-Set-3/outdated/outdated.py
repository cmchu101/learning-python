def main():
    months = [
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December"
    ]

    year, month, day = is_correct_format(months, 'Date: ')
    print(f'{year}-{month:02}-{day:02}')

def is_correct_format(months, prompt):
    while True:
        date = input(prompt).strip()
        if ',' in date:
            correct_format = date.replace(',','').split(' ')
            if correct_format[0].isdigit():
                continue
            year, month, day = correct_format[2], int(months.index(correct_format[0])+1), int(correct_format[1])
            if 1 <= day <= 31 and 1 <= month <= 12:
                return year, month, day
        elif '/' in date:
            correct_format = date.split('/')
            if correct_format[0].isalpha():
                continue
            year, month, day = correct_format[2], int(correct_format[0]), int(correct_format[1])
            if 1 <= day <= 31 and 1 <= month <= 12:
                return year, month, day
main()
user = input('File Name: ').lower().strip()

if user.endswith('.gif'):
    print('image/gif', end='')
elif user.endswith('.jpg') or user.endswith('.jpeg'):
    print('image/jpeg', end='')
elif user.endswith('.png'):
    print('image/png', end='')
elif user.endswith('.pdf'):
    print('application/pdf', end='')
elif user.endswith('.txt'):
    print('text/plain', end='')
elif user.endswith('.zip'):
    print('application/zip', end='')
else:
    print('application/octet-stream', end='')
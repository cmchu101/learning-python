# Each coke is 50 cent
due = 50
accepted_coins = ['5', '10', '25']

# Infinitely loops until due hits 0, will continuously prompt user for coin amount then
# subtracts input from due amount. 
while due > 0:
    print('Amount Due: ' + str(due))
    coin = input('Insert Coin: ')
    # only accepts 5, 10, and 25 cents
    if coin in accepted_coins:
        due = due-int(coin)
print('Change Owed: '+str(due).replace('-',''))

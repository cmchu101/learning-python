# utilizes the coincap API to pull JSON info on current BTC info, takes a number as an arg and prints current BTC price times number.

import sys, requests

def main():
    ...
    if len(sys.argv) < 2 or len(sys.argv) > 2:
        sys.exit('Missing command-line argument')
    elif not isinstance(float(sys.argv[1]), (int, float)):
        sys.exit('Command-line argument is not a number')
    
    r = requests.get('https://rest.coincap.io/v3/assets/bitcoin?apiKey=62617b5f4d70abfa91906a1626e7c119e7fa6e801b126e93c969edc5b1df50ca')
    
    stored_json = r.json()['data']
    amount = float(stored_json['priceUsd']) * float(sys.argv[1])
    print(f"${amount:,.4f}")

if __name__ == '__main__':
    main()
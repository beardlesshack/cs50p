# Expects the user to specify as a command-line argument the number of Bitcoins, 𝑛, that they would like to buy. If that argument cannot be converted to a float, the program should exit via sys.exit with an error message.
# Queries the API for the CoinCap Bitcoin Price Index at rest.coincap.io/v3/assets/bitcoin?apiKey=YourApiKey. You should replace YourApiKey with the actual API key you obtained from your CoinCap account dashboard,
# which returns a JSON object, among whose nested keys is the current price of Bitcoin as a float. Be sure to catch any exceptions.
import json
import sys
import requests

def main():
    # 1. Validate command-line argument
    if len(sys.argv) != 2:
        sys.exit("Missing command-line argument")

    try:
        bitcoins = float(sys.argv[1])
    except ValueError:
        sys.exit("Command-line argument is not a number")

    # 2. Query CoinCap API
    try:
        response = requests.get(
            "https://rest.coincap.io/v3/assets/bitcoin",
            params={"apiKey": "abd997595b089fa034fcbc824d990221368d89f419a403ee17ec173a1341db1a"}
        )
        response.raise_for_status()
        data = response.json()
        price = float(data["data"]["priceUsd"])
    except Exception:
        sys.exit("Error fetching Bitcoin price")

    # 3. Calculate and print cost
    total = bitcoins * price
    print(f"${total:,.4f}")


if __name__ == "__main__":
    main()

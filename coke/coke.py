def main():
    due = 50

    while due > 0:
        print(f"Amount Due: {due}")
        insert = int(input("Insert Coin: "))

        if insert in [25, 10, 5]:
            due -= insert

    if due <= 0:
        print("Change Owed:", abs(due))

if __name__ == "__main__":
    main()

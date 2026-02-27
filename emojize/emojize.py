# prompts the user for a str in English and then outputs the “emojized” version of that str, converting any codes (or aliases) therein to their corresponding emoji.
import emoji


def main():

    user = input("Input: ")
    emojized = emoji.emojize(user, language="alias")
    print(f"Output: {emojized}")

if __name__ == "__main__":
    main()

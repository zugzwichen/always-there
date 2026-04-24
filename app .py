import time

def romantic_surprise():
    # 1. The Heart Shape
    heart = [
        "  ***     ***  ",
        " *****   ***** ",
        "******* *******",
        "***************",
        " ************* ",
        "  ***********  ",
        "   *********   ",
        "    *******    ",
        "     *****     ",
        "      ***      ",
        "       *       "
    ]

    for line in heart:
        print(line.center(40))
        time.sleep(0.1)

    print("\n" + "="*40 + "\n")

    # 2. Your Personal Message
    message = [
        "To my amazing girlfriend...",
        "I wanted to code something special just for you.",
        "Thank you for always being my biggest support.",
        "When things got tough, you were right there.",
        "You make every day better just by being in it.",
        "I love you more than words (or code) can say! ❤️"
    ]

    for phrase in message:
        for char in phrase:
            print(char, end='', flush=True)
            time.sleep(0.05)
        print() # New line after each phrase
        time.sleep(0.5)

    print("\n" + "="*40)

if __name__ == "__main__":
    romantic_surprise()

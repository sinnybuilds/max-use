import os
from .bot import Ducky, DuckyError
from .storage import Storage


def main() -> None:
    bot = Ducky(Storage(os.environ.get("DUCKY_DATA", "data/ducky.json")))
    print("Hello! I'm Ducky 🦆  What can I do for you? (type help)")
    while True:
        try:
            line = input("> ")
        except EOFError:
            break
        if line.strip().lower() == "bye":
            break
        try:
            print(bot.handle(line))
        except DuckyError as e:
            print(e)
    print("Bye. Hope to see you again soon!")


if __name__ == "__main__":
    main()

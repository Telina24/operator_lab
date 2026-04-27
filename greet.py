def countdown_greeter(name: str, start_count: int = 9) -> None:
    """
    Greets a user while counting down from a specified number.
    """
    for count in range(start_count, -1, -1):
        print(f"Greetings, {name} {count}, welcome to the lab!")

if __name__ == "__main__":
    MY_NAME = "Taru"
    countdown_greeter(MY_NAME)
      
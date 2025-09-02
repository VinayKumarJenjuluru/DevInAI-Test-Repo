"""A simple Python script for testing purposes."""


def greet(name: str) -> str:
    """Return a greeting message for the given name."""
    return f"Hello, {name}!"


def main():
    """Main function to run the script."""
    print(greet("World"))
    print("This is a test script for the DevInAI-Test-Repo.")
    print("Perfect for testing draft PR functionality!")
    print("Added this line to demonstrate a simple change for the draft PR.")


if __name__ == "__main__":
    main()

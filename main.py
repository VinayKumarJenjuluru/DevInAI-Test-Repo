#!/usr/bin/env python3
"""
A simple Python script for testing purposes.
"""


def greet(name: str) -> str:
    """Return a greeting message."""
    return f"Hello, {name}!"


def main():
    """Main function."""
    print(greet("World"))
    print("This is a test script for DevInAI-Test-Repo")
    print("Added a simple test change for the draft PR!")


if __name__ == "__main__":
    main()

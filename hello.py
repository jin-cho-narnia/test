def greet(name: str) -> str:
    return f"Hello, {name}!"


def word_count(text: str) -> int:
    return len(text.split())


if __name__ == "__main__":
    print(greet("World"))
    print(f"Words: {word_count('hello world foo bar')}")

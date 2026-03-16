def greet(name: str) -> str:
    return f"Hello, {name}!"


def whisper(name: str) -> str:
    return greet(name).lower()


if __name__ == "__main__":
    print(greet("World"))
    print(whisper("World"))

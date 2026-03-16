def greet(name: str) -> str:
    return f"Hello, {name}!"


def greet_all(*names: str) -> list[str]:
    return [greet(name) for name in names]


if __name__ == "__main__":
    print(greet("World"))
    print(greet_all("Alice", "Bob", "Charlie"))

def greet(name: str) -> str:
    return f"Hello, {name}!"


def repeat(name: str, times: int = 3) -> str:
    return (greet(name) + " ") * times


if __name__ == "__main__":
    print(greet("World"))
    print(repeat("World", 2))

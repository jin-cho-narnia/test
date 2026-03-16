def greet(name: str) -> str:
    return f"Hello, {name}!"


def shout(name: str) -> str:
    return greet(name).upper()


if __name__ == "__main__":
    print(greet("World"))
    print(shout("World"))

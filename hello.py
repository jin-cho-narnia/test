def greet(name: str) -> str:
    return f"Hello, {name}!"


def slug(text: str) -> str:
    return text.lower().replace(" ", "-")


if __name__ == "__main__":
    print(greet("World"))
    print(slug("Hello World Test"))

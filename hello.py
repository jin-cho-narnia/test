def greet(name: str) -> str:
    return f"Hello, {name}!"


def reverse(text: str) -> str:
    return text[::-1]


if __name__ == "__main__":
    print(greet("World"))
    print(reverse("Hello"))

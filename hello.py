def greet(name: str) -> str:
    return f"Hello, {name}!"


def truncate(text: str, max_len: int = 10) -> str:
    return text[:max_len] + "..." if len(text) > max_len else text


if __name__ == "__main__":
    print(greet("World"))
    print(truncate("Hello World, this is a long string"))

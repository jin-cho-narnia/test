def greet(name: str) -> str:
    return f"Hello, {name}!"


def capitalize_words(text: str) -> str:
    return " ".join(w.capitalize() for w in text.split())


if __name__ == "__main__":
    print(greet("World"))
    print(capitalize_words("hello world foo bar"))

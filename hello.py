def greet(name: str) -> str:
    return f"Hello, {name}!"


def count_vowels(text: str) -> int:
    return sum(1 for c in text.lower() if c in "aeiou")


if __name__ == "__main__":
    print(greet("World"))
    print(f"Vowels: {count_vowels('Hello World')}")

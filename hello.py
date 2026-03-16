def greet(name: str) -> str:
    return f"Hello, {name}!"


def is_palindrome(text: str) -> bool:
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


if __name__ == "__main__":
    print(greet("World"))
    print(is_palindrome("racecar"))
    print(is_palindrome("hello"))

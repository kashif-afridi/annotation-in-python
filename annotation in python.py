def is_even(number: int) -> bool:
    return number % 2 == 0


number: int = int(input("Enter an integer: "))

result: bool = is_even(number)

if result:
    print(f"{number} is even")
    print(f"Is even: {True}")

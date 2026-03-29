import argparse
import math


def parse_number() -> int:
    parser = argparse.ArgumentParser(
        description="Display all prime numbers from 1 up to the given whole number."
    )
    parser.add_argument(
        "number",
        nargs="?",
        help="A whole number greater than or equal to 1.",
    )
    args = parser.parse_args()

    raw_value = args.number
    if raw_value is None:
        raw_value = input("Enter a whole number: ").strip()

    try:
        number = int(raw_value)
    except ValueError as exc:
        raise SystemExit("Please enter a valid whole number.") from exc

    if number < 1:
        raise SystemExit("Please enter a whole number greater than or equal to 1.")

    return number


def is_prime(number: int) -> bool:
    if number == 2:
        return True
    if number < 2 or number % 2 == 0:
        return False

    limit = math.isqrt(number)
    for divisor in range(3, limit + 1, 2):
        if number % divisor == 0:
            return False
    return True


def primes_up_to(limit: int) -> list[int]:
    if limit < 2:
        return []

    primes = [2]
    for candidate in range(3, limit + 1, 2):
        if is_prime(candidate):
            primes.append(candidate)
    return primes


def main() -> None:
    number = parse_number()
    primes = primes_up_to(number)

    if primes:
        print(" ".join(str(prime) for prime in primes))
    else:
        print("No prime numbers found.")


if __name__ == "__main__":
    main()

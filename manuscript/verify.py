"""Certify the finite threshold comparisons using integer arithmetic."""

from fractions import Fraction
from math import isqrt, prod


def prime(candidate):
    return candidate >= 2 and all(
        candidate % divisor for divisor in range(2, isqrt(candidate) + 1)
    )


def require(condition, explanation):
    if not condition:
        raise SystemExit(explanation)


primes = [candidate for candidate in range(2, 24) if prime(candidate)]
require(primes[:3] == [2, 3, 5], "The third prime must be 5.")
block = primes[2:]
ordinary = [Fraction(value, value - 1) for value in block]
perturbed = [
    factor + Fraction(1, value**2) for value, factor in zip(block, ordinary, strict=True)
]
require(all(factor > 1 for factor in ordinary + perturbed), "Products must increase.")

for label, factors, length, expected_before, expected_at in (
    ("a", ordinary, 7, Fraction(323323, 165888), Fraction(676039, 331776)),
    ("KS", perturbed, 6, Fraction(73039188560769, 37066020992000),
     Fraction(4293081194294089, 2058589781248000)),
):
    before = prod(factors[: length - 1])
    at = prod(factors[:length])
    require(before == expected_before and at == expected_at and before < 2 < at,
            f"Unexpected crossing for {label}(3).")
    print(f"{label}(3) = {length}: preceding product {before} < 2 < crossing product {at}")


def sieve(limit):
    is_prime = bytearray(b"\x01") * (limit + 1)
    is_prime[:2] = b"\x00\x00"
    for candidate in range(2, isqrt(limit) + 1):
        if is_prime[candidate]:
            start = candidate**2
            is_prime[start::candidate] = bytes((limit - start) // candidate + 1)
    return [candidate for candidate, flag in enumerate(is_prime) if flag]


def compare_crossings(primes, cutoff, limit):
    scale = 10**30
    count = 0
    fourth_exceptions = []
    for start, first in enumerate(primes):
        if first >= cutoff:
            break
        ordinary_lower = ordinary_upper = quadratic_lower = quartic_lower = scale
        quartic_upper = scale
        for index in range(start, len(primes)):
            value = primes[index]
            denominator = value - 1
            next_ordinary_lower = ordinary_lower * value // denominator
            next_ordinary_upper = (ordinary_upper * value + denominator - 1) // denominator
            if next_ordinary_lower > 2 * scale:
                require(quadratic_lower > 2 * scale,
                        f"Quadratic comparison uncertified at starting prime {first}.")
                if quartic_lower > 2 * scale:
                    fourth_exceptions.append((start + 1, first, value))
                elif quartic_upper > 2 * scale:
                    raise SystemExit(f"Quartic comparison uncertified at starting prime {first}.")
                count += 1
                break
            require(next_ordinary_upper <= 2 * scale,
                    f"Ordinary crossing uncertified at starting prime {first}.")
            ordinary_lower, ordinary_upper = next_ordinary_lower, next_ordinary_upper
            square, fourth = value**2, value**4
            quadratic_lower = quadratic_lower * (value * square + denominator) // (denominator * square)
            quartic_num, quartic_den = value * fourth + denominator, denominator * fourth
            quartic_lower = quartic_lower * quartic_num // quartic_den
            quartic_upper = (quartic_upper * quartic_num + quartic_den - 1) // quartic_den
        else:
            raise SystemExit(f"No crossing through {limit} at starting prime {first}.")
    return count, fourth_exceptions


cutoff, limit = 1000, 1_100_000
count, exceptions = compare_crossings(sieve(limit), cutoff, limit)
require(count == 168, "Unexpected number of starting primes.")
print(f"a(n) > KS(n) for all {count} starting primes below {cutoff}.")
print(f"Strict fourth-power comparisons (index, starting prime, ordinary terminal prime): {exceptions}")

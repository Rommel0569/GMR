import random

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def mod_exp(base, exp, mod):
    result = 1
    base %= mod

    while exp > 0:
        if exp & 1:
            result = (result * base) % mod

        base = (base * base) % mod
        exp >>= 1

    return result


def is_prime(n):

    if n < 2:
        return False

    if n == 2:
        return True

    if n % 2 == 0:
        return False

    i = 3

    while i * i <= n:

        if n % i == 0:
            return False

        i += 2

    return True


def generate_prime(bits=8):

    while True:

        candidate = random.getrandbits(bits)

        if candidate % 2 == 0:
            candidate += 1

        if is_prime(candidate):
            return candidate


def generate_coprime(n):

    while True:

        x = random.randint(2, n - 1)

        if gcd(x, n) == 1:
            return x
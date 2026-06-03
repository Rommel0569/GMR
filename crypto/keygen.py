from utils.math_utils import (
    generate_prime
)


class KeyGenerator:

    def __init__(self):

        self.public_key = None
        self.private_key = None

    def generate_keys(self):

        p = generate_prime(8)
        q = generate_prime(8)

        while p == q:
            q = generate_prime(8)

        n = p * q

        self.public_key = {
            "N": n
        }

        self.private_key = {
            "p": p,
            "q": q
        }

        return (
            self.public_key,
            self.private_key
        )
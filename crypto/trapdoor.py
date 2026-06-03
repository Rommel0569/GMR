from utils.math_utils import mod_exp


class TrapdoorFunctions:

    @staticmethod
    def f0(z, n):

        return mod_exp(z, 2, n)

    @staticmethod
    def f1(z, n):

        return (4 * mod_exp(z, 2, n)) % n

    @staticmethod
    def g0(z, n):

        return (2 * mod_exp(z, 2, n)) % n

    @staticmethod
    def g1(z, n):

        return (8 * mod_exp(z, 2, n)) % n

    @staticmethod
    def generate_tag(value, n):

        return TrapdoorFunctions.f0(value, n)
class PseudoRandomGenerator:

    def __init__(self, seed=12345):
        self.seed = seed

    def next(self):

        self.seed = (
            1103515245 * self.seed + 12345
        ) % (2 ** 31)

        return self.seed

    def next_range(self, low, high):

        return low + self.next() % (
            high - low + 1
        )
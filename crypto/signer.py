from tree.ref_tree import RefTree
from utils.sha256 import sha256


class Signer:

    def __init__(self, public_key):

        self.public_key = public_key

        self.tree = RefTree(
            public_key["N"]
        )

    def secure_hash(self, message):

        return sha256(message)

    def sign(self, message):

        leaf = self.tree.get_random_leaf()

        path = self.tree.get_path_to_leaf(
            leaf
        )

        hash_value = self.secure_hash(
            message
        )

        signature = {

            "message": message,

            "hash": hash_value,

            "path": [
                node.name
                for node in path
            ],

            "tags": [
                node.tag
                for node in path
            ]
        }

        return signature
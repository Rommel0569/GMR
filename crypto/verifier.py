from utils.sha256 import sha256


class Verifier:

    def verify(self, signature):

        calculated_hash = sha256(
            signature["message"]
        )

        if calculated_hash != signature["hash"]:
            return False

        if len(signature["path"]) < 2:
            return False

        if len(signature["tags"]) != len(
            signature["path"]
        ):
            return False

        return True
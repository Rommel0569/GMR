from tree.ref_node import RefNode
from crypto.trapdoor import TrapdoorFunctions
import random


class RefTree:

    def __init__(self, n):

        self.n = n

        self.root = RefNode("ROOT")

        self.leaves = []

        self.build_tree()

    def build_tree(self):

        level1 = []

        for i in range(3):

            child = RefNode(f"R{i+1}")

            child.tag = TrapdoorFunctions.generate_tag(
                i + 10,
                self.n
            )

            self.root.add_child(child)

            level1.append(child)

        count = 1

        for node in level1:

            for _ in range(3):

                leaf = RefNode(f"L{count}")

                leaf.tag = TrapdoorFunctions.generate_tag(
                    count + 100,
                    self.n
                )

                node.add_child(leaf)

                self.leaves.append(leaf)

                count += 1

    def get_random_leaf(self):

        return random.choice(self.leaves)

    def get_path_to_leaf(self, target):

        path = []

        def dfs(node):

            path.append(node)

            if node == target:
                return True

            for child in node.children:

                if dfs(child):
                    return True

            path.pop()

            return False

        dfs(self.root)

        return path

    def tree_string(self):

        text = "ROOT\n"

        for branch in self.root.children:

            text += f"├── {branch.name}\n"

            for leaf in branch.children:

                text += f"│   ├── {leaf.name}\n"

        return text
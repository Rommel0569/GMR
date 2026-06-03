class RefNode:

    def __init__(self, name):

        self.name = name

        self.tag = None

        self.children = []

    def add_child(self, node):

        self.children.append(node)

    def __str__(self):

        return f"Node({self.name})"
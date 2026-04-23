from nodes import Node


class SplayTree:
    def __init__(self):
        self.root = None

    def insert(self, process):
        pass

    def search(self, vruntime):
        pasos = 0
        actual = self.root

        while actual is not None:
            pasos += 1
            if vruntime == actual.process.vruntime:
                return actual, pasos
            elif vruntime < actual.process.vruntime:
                actual = actual.left
            else:
                actual = actual.right

        return None, pasos

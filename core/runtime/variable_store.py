class VariableStore:

    def __init__(self):
        self.variables = {}

    def set(self, key, value):
        self.variables[key] = value

    def get(self, key):
        return self.variables.get(key)

    def exists(self, key):
        value = self.variables.get(key)
        return value is not None and value != ""

    def all(self):
        return self.variables
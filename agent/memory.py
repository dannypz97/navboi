import json

class Memory:
    def __init__(self):
        self.actions = []

    def add(self, action):
        self.actions.append(action)

    def summarize(self, prev=10):
        return "\n".join([json.dumps(action) for action in self.actions[-prev:]])
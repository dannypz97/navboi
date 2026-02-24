from .executor import Executor

class Observer:
    def __init__(self, executor: Executor):
        self.executor = executor

    def observe(self):
        dom = self.executor.get_dom()

        return {
            "url": self.executor.page.url,
            "title": self.executor.page.title(),
            "dom_excerpt": dom[:5000],
        }
"""A small day planner."""


class Planner:
    def __init__(self):
        self.tasks = []

    def add(self, time, title):
        if not title.strip():
            raise ValueError("A task needs a title.")
        self.tasks.append((time, title.strip()))

    def day(self):
        """The tasks, earliest first."""
        return sorted(self.tasks)

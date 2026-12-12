from typing import List


class TaskItem:
    def __init__(self, title: str, priority: int) -> None:
        self.title = title
        self.priority = priority

    def __str__(self) -> str:
        return f'{self.title} (приоритет {self.priority})'


class TaskIterator:
    def __init__(self, tasks: List[TaskItem]) -> None:
        self._tasks = list(tasks)
        self._index = 0

    def __iter__(self) -> 'TaskIterator':
        return self

    def __next__(self) -> TaskItem:
        if self._index < len(self._tasks):
            task = self._tasks[self._index]
            self._index += 1
            return task
        raise StopIteration


class TaskList:
    def __init__(self) -> None:
        self._tasks: List[TaskItem] = []

    def add_task(self, task: TaskItem) -> None:
        self._tasks.append(task)

    def __iter__(self) -> TaskIterator:
        return TaskIterator(self._tasks)

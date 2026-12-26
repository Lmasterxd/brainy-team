"""Brainy Team - a tiny, dependency-free task orchestrator for AI agents.

Assign tasks to named workers, track status, and collect results.
No network, no telemetry, no external dependencies.
"""
from dataclasses import dataclass, field
from enum import Enum


class Status(Enum):
    PENDING = "pending"
    RUNNING = "running"
    DONE = "done"
    FAILED = "failed"


@dataclass
class Task:
    title: str
    worker: str
    status: Status = Status.PENDING
    result: str = ""


@dataclass
class Team:
    """A small team of named workers with a shared task list."""
    workers: list = field(default_factory=list)
    tasks: list = field(default_factory=list)

    def add_worker(self, name: str) -> None:
        if name not in self.workers:
            self.workers.append(name)

    def assign(self, title: str, worker: str) -> Task:
        if worker not in self.workers:
            raise ValueError(f"unknown worker: {worker}")
        task = Task(title=title, worker=worker)
        self.tasks.append(task)
        return task

    def complete(self, task: Task, result: str) -> None:
        task.status = Status.DONE
        task.result = result

    def fail(self, task: Task, reason: str) -> None:
        task.status = Status.FAILED
        task.result = reason

    def open_tasks(self) -> list:
        return [t for t in self.tasks if t.status in (Status.PENDING, Status.RUNNING)]

    def summary(self) -> dict:
        counts = {s.value: 0 for s in Status}
        for task in self.tasks:
            counts[task.status.value] += 1
        return counts

import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from brainy_team import Status, Team


def test_assign_and_complete():
    team = Team()
    team.add_worker("worker1")
    task = team.assign("Write the docs", "worker1")
    assert task.status == Status.PENDING
    team.complete(task, "Docs written")
    assert task.status == Status.DONE
    assert task.result == "Docs written"


def test_unknown_worker_rejected():
    team = Team()
    with pytest.raises(ValueError):
        team.assign("Write the docs", "unknown")


def test_open_tasks():
    team = Team()
    team.add_worker("worker1")
    open_task = team.assign("First task", "worker1")
    done_task = team.assign("Second task", "worker1")
    team.complete(done_task, "Done")
    assert team.open_tasks() == [open_task]

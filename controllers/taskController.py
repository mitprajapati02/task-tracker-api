from typing import Literal

from fastapi import HTTPException, status

from models.taskModel import Task


tasks: list[Task] = []


def create_task_controller(task: Task) -> Task:
    tasks.append(task)
    return task



def get_task_by_id_controller(task_id: int) -> Task:
    for task in tasks:
        if task.task_id == task_id:
            return task

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Task not found",
    )


def update_task_status_controller(
    task_id: int, new_status: Literal["pending", "in_progress", "completed"]
) -> Task:
    task = get_task_by_id_controller(task_id)
    task.status = new_status
    return task




def get_tasks_controller(task_status: str | None = None) -> list[Task]:
    if task_status is None:
        return tasks
    return [task for task in tasks if task.status == task_status]
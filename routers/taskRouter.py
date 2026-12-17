from typing import Literal

from fastapi import APIRouter, Body, Query, status as http_status

from controllers.taskController import (
    create_task_controller,
    get_task_by_id_controller,
    get_tasks_controller,
    update_task_status_controller,
)
from models.taskModel import Task


task_router = APIRouter(prefix="/tasks", tags=["tasks"])

@task_router.post("", response_model=Task, status_code=http_status.HTTP_201_CREATED)
def create_task(task: Task) -> Task:
    return create_task_controller(task)


@task_router.get("", response_model=list[Task])
def get_tasks(
    status: Literal["pending", "in_progress", "completed"] | None = Query(default=None),
) -> list[Task]:
    return get_tasks_controller(status)


@task_router.get("/{task_id}", response_model=Task)
def get_task(task_id: int) -> Task:
    return get_task_by_id_controller(task_id)


@task_router.patch("/{task_id}/status", response_model=Task)
def update_task_status(
    task_id: int,
    status: Literal["pending", "in_progress", "completed"] = Body(..., embed=True),
) -> Task:
    return update_task_status_controller(task_id, status)

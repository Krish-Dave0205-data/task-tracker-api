from fastapi import APIRouter
from models.task_model import Task, TaskStatus
from controllers import task_controller
from typing import Optional, Literal

router = APIRouter()


@router.post("/tasks")
def add_task(task: Task):
    return task_controller.add_task(task)


@router.get("/tasks")
def get_tasks(
    status: Optional[Literal[
        "pending", "in_progress", "completed"
    ]] = None
):
    return task_controller.get_tasks(status)


@router.get("/tasks/{task_id}")
def get_task(task_id: int):
    return task_controller.get_task(task_id)


@router.patch("/tasks/{task_id}/status")
def update_status(task_id: int, data: TaskStatus):
    return task_controller.update_status(task_id, data)
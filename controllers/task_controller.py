from fastapi import HTTPException
from models.task_model import Task, TaskStatus

tasks = []

def add_task(task: Task):
    tasks.append(task)
    return task


def get_tasks(status=None):
    if status is not None:
        return [task for task in tasks
                if task.status == status]
    return tasks


def get_task(task_id: int):
    for task in tasks:
        if task.task_id == task_id:
            return task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


def update_status(task_id: int, data: TaskStatus):
    for task in tasks:
        if task.task_id == task_id:
            task.status = data.status
            return task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )
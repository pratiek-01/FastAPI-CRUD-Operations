from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

task_list=[]

class TaskModel(BaseModel):
    id:int
    title:str
    completed:bool

#CREATE
@app.post("/tasks")
def create_task(new_task:TaskModel):
    task_list.append(new_task)
    return {
        "message":"Task added",
        "data":new_task
    }

#READ ALL
@app.get("/tasks")
def get_all_tasks():
    return task_list


#READ SINGLE DATA
@app.get("/tasks/{tasks_id}")
def get_single_task(task_id:int):
    for existing_task in task_list:
        if existing_task.id == task_id:
            return existing_task

    return {"error":"Task not found"}

#UPDATE
@app.put("/tasks/{tasks_id}")
def update_task(task_id:int,updated_task:TaskModel):
    for index,existing_task in enumerate(task_list):
        if existing_task.id==task_id:
            task_list[index]=updated_task

            return {
                "message":"Task Updated",
                "data":updated_task
            }
    return {"error":"Task not found"}


#DELETE
@app.delete("/tasks/{tasks_id}")
def delete_task(task_id:int):
    for index,existing_task in enumerate(task_list):
        if existing_task.id==task_id:
            task_list.pop(index)

            return {
                "message":"Task deleted"
            }
    return {
        "error":"task not found"
    }
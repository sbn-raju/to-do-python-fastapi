from fastapi import FastAPI, Body
from pydantic import BaseModel, Field

app = FastAPI()


@app.get("/")
def root_route():
    return {
        "success": "true",
        "message": "Server is running!"
    }

"""Creating the dumpy database where we will manipulate the data."""
"""Tasks to complete: 
1. Adding the new to-do. --> Done (/create-task)
2. Marking the to-do as completed or partially completed. --> Done (/update-task-status/{task_id})
3. Updating the existing to-do task.
4. Deleting the to-do from the database"""


"""Here, for our ease we will take the list as the database."""
# database = [
#     {
#         "task_id": "task_01",
#         "task_name": "task_name",
#         "task_description": "task_description",
#         "task_status": "completed | pending | active"
#     }
# ]
"""The above the the sample of the database record which we will be working on."""

# Centralized Database
database = []

"""Here, we will create the pydantic models using pydantic models."""

class CreateTaskResponse(BaseModel):
    task_id: str = Field(description="This is the ID of the task.")
    task_name: str = Field(description="This name of the task which will be created by the user.")
    task_description: str = Field(description="This description of the task which will be created by the user.")
    task_status: str = Field(description="This is the status of the task. Which will set to pending by default.")


class TaskUpdateRequest(BaseModel):
    task_status: str = Field(description="This is the status of the task.")


class UpdatedTaskRequest(BaseModel):
    task_name: str = Field(description="This name of the task which will be created by the user.")
    task_description: str = Field(description="This description of the task which will be created by the user.")
    task_status: str = Field(description="This is the status of the task. Which will set to pending by default.")


@app.post("/create-task")
def create_task_route(task: CreateTaskResponse):

    # Destructuring the model to Dict
    task = task.model_dump()

    # Getting the user sent data.
    print(f"Data getting from the user: {task["task_id"]}, {task["task_name"]}, {task["task_status"]}")

    # Saving the data into the database which is temp our list.
    database.append(task)

    # Database after the saving the task data.
    print(database)

    # Sending the response back to the user(Client).
    return {
        "success": "true",
        "message": "Task has been created successfully",
        "task_details": {
            "task_id": task["task_id"],
            "task_name": task["task_name"]
        }
    }

@app.get("/get-all-tasks")
def get_all_tasks():
    return {
        "success": "true",
        "data": database
    }


@app.put("/update-task-status/{task_id}")
def update_task_status(task_id: str, task_status: TaskUpdateRequest):

    # Parsing the data from the pydantic object to the dict.
    task_status = task_status.model_dump()

    # Getting the path parameters.
    print(f"Data getting from the user: {task_id}, {task_status}")

    # Flag for update is done or not.
    update_success_flag = False

    # Updating the status of the task.
    for task in database:

        if task["task_id"] == task_id:
            print("Task Id Found.")

            task["task_status"] = task_status["task_status"]
            update_success_flag = True


    if update_success_flag:
        print("Task Updated Successfully!")

        return {
            "success": "true",
            "message": f"Status of the task with task_id {task_id} has been updated successfully.",
            "task_details": {
                "task_id" : task_id,
                "task_status": task_status,
                "task_status_updated": update_success_flag
            }
        }

    return {
        "success": "false",
        "message": f"Status of the task with task_id {task_id} is not found in the database.",
        "task_details": {
            "task_id": task_id,
            "task_status": task_status,
            "task_status_updated": update_success_flag
        }
    }


@app.delete("/delete-task/{task_id}")
def delete_task(task_id: str):

    # Deleting the task with the Task Id.
    index = 0

    # Creating the variable to store the deleted task.
    deleted_task = {}

    for task in database:

        if task["task_id"] == task_id:
            print("Task found! Deleting the task")
            deleted_task = database.pop(index)
            break

        # Updating the index after the check.
        index = index + 1

    if index != len(database):
        print("Task deleted Successfully!")

        return {
            "success": "true",
            "message": f"Task with task_id {task_id} has been deleted successfully.",
            "task_details": {
                "task_id": deleted_task["task_id"],
                "task_name": deleted_task["task_name"],
                "task_status": deleted_task["task_status"],
                "task_description" : deleted_task["task_description"]
            }
        }

    return {
        "success": "false",
        "message": f"Task with task_id {task_id} is not found in the database.",
        "task_details": {
            "task_id": deleted_task["task_id"],
            "task_name": deleted_task["task_name"],
            "task_status": deleted_task["task_status"],
            "task_description" : deleted_task["task_description"]
        }
    }



@app.put("/update-task-details/{task_id}")
def update_task_details(task_id: str, updated_task: UpdatedTaskRequest):

    # Parsing the pydantic object into the dict type
    updated_task = updated_task.model_dump()

    # Getting the path parameters.
    print(f"Data getting from the user: {updated_task["task_name"]}, {task_id}")


    # Flag for update is done or not.
    update_success_flag = False

    # Finding the task in the database and updating the task.
    for task in database:

         if task["task_id"] == task_id:
             print("Task found!, Updating the task")

             task["task_name"] = updated_task["task_name"]
             task["task_description"] = updated_task["task_description"]
             task["task_status"] = updated_task["task_status"]
             update_success_flag = True
             break

    if update_success_flag:
        print("Task Updated Successfully!")

        return {
            "success": "true",
            "message": f"Status of the task with task_id {task_id} has been updated successfully.",
        }

    return {
        "success": "false",
        "message": f"Status of the task with task_id {task_id} is not found in the database.",
    }










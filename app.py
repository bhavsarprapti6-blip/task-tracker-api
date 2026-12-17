# Task Tracker API

tasks = []

def filter_tasks(status):
    return [task for task in tasks if task["status"] == status]

print("Future Task Filter feature added successfully!")
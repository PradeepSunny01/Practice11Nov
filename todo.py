task = []
<<<<<<< HEAD
def add_task(task):
    tasks.append(task)
    print(f'Task added: {task}')
=======
def list_tasks():
   for i, task in enumerate(tasks, start=1):
    print(f'{i}. {task}')
>>>>>>> list-tasks
def delete_task(index):
   removed = tasks.pop(index-1):
   print(f'Task removed: {removed}')

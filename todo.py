task = []
def list_tasks():
   for i, task in enumerate(tasks, start=1):
    print(f'{i}. {task}')

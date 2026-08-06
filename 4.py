new_tasks = ['task_001', 'task_011', 'task_007', 'task_015', 'task_005']
completed_tasks = ['task_002', 'task_012', 'task_006']

'''
1 задание
'''
print("new_tasks:", new_tasks)
print("completed_tasks:", completed_tasks)

completed_tasks.append(new_tasks.pop(new_tasks.index('task_005')))
print("1 задание, задачи в completed_tasks:", ", ".join(completed_tasks))

'''
2 задание
'''
new_tasks.remove('task_007')
print("2 задание, задачи в new_tasks:", ", ".join(new_tasks))


'''
3 задание
'''
print("3 задание, приоритетная задача new_tasks:", new_tasks[-1])

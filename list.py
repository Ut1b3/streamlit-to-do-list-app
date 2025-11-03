from dataclasses import dataclass, field
from typing import List
from tasks import Task
import streamlit as st
     

@dataclass
class ToDoList:
    tasks: list[Task] = field(default_factory=list)

    def add_task(self, task: Task):
        self.tasks.append(task)

    def remove_task(self, id: int):
        del self.tasks[id]


    def mark_task_completed(self, task: Task):
        if task in self.tasks:
            task.completed = True
    
    def mark_task_incomplete(self, task: Task):
        if task in self.tasks:
            task.completed = False
            
    def get_number_of_tasks(self) -> int:
        return len(self.tasks)
    
    def get_number_of_completed_tasks(self) -> int:
        return len([task for task in self.tasks if task.completed])



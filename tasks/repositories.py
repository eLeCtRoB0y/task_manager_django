# tasks/repositories.py
import json
import os
from django.utils import timezone
from .models import Task, WorkTask, LearningTask

DATA_FILE = "tasks.json"

class TaskRepository:
    @staticmethod
    def export_to_json():
        """Сохраняет все задачи в JSON (для 5+ Главы 1)"""
        tasks = Task.objects.select_related().all()
        data = []
        for task in tasks:
            base = {
                "id": str(task.id),
                "title": task.title,
                "description": task.description,
                "created_at": task.created_at.isoformat(),
                "due_date": task.due_date.isoformat() if task.due_date else None,
                "priority": task.priority,
                "type": task.__class__.__name__,
            }
            if isinstance(task, WorkTask):
                base.update({"project_name": task.project_name, "client": task.client})
            elif isinstance(task, LearningTask):
                base.update({"subject": task.subject, "hours_to_complete": task.hours_to_complete})
            data.append(base)

        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    @staticmethod
    def get_all():
        return Task.objects.select_related().all()

    @staticmethod
    def get_by_id(task_id):
        try:
            return Task.objects.get(id=task_id)
        except Task.DoesNotExist:
            return None

    @staticmethod
    def delete(task_id):
        task = TaskRepository.get_by_id(task_id)
        if task:
            task_id_str = str(task.id)
            task.delete()
            print(f"✅ Задача с ID {task_id_str} успешно удалена.")
            return True
        return False

    @staticmethod
    def get_by_type(task_type):
        if task_type == "WorkTask":
            return WorkTask.objects.all()
        elif task_type == "LearningTask":
            return LearningTask.objects.all()
        else:
            # Только базовые задачи (не наследники)
            return Task.objects.filter(worktask__isnull=True, learningtask__isnull=True)

    @staticmethod
    def search(query):
        from django.db.models import Q
        return Task.objects.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(worktask__project_name__icontains=query) |
            Q(worktask__client__icontains=query) |
            Q(learningtask__subject__icontains=query)
        ).distinct()
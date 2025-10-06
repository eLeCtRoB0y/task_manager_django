# tasks/models.py
from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone
import uuid

class Task(models.Model):
    PRIORITY_CHOICES = [
        ('L', 'Low'),
        ('M', 'Medium'),
        ('H', 'High'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    due_date = models.DateTimeField(null=True, blank=True)
    priority = models.CharField(max_length=1, choices=PRIORITY_CHOICES, default='M')

    def clean(self):
        if self.due_date and self.due_date < timezone.now():
            raise ValidationError("Срок выполнения не может быть в прошлом!")
        if self.priority not in dict(self.PRIORITY_CHOICES):
            raise ValidationError("Недопустимый приоритет.")

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"[{self.get_priority_display()}] {self.title} (ID: {self.id})"

    class Meta:
        ordering = ['-created_at']

class WorkTask(Task):
    project_name = models.CharField(max_length=100)
    client = models.CharField(max_length=100)

    def __str__(self):
        return f"[WORK] {self.title} | Проект: {self.project_name} | Клиент: {self.client}"

class LearningTask(Task):
    subject = models.CharField(max_length=100)
    hours_to_complete = models.PositiveIntegerField()

    def __str__(self):
        return f"[LEARN] {self.title} | Предмет: {self.subject} | Часов: {self.hours_to_complete}"
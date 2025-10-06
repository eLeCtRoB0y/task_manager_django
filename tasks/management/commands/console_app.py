# tasks/management/commands/console_app.py
from django.core.management.base import BaseCommand
from tasks.repositories import TaskRepository
from tasks.models import Task, WorkTask, LearningTask
from datetime import datetime

class Command(BaseCommand):
    help = "Консольное приложение для управления задачами"

    def handle(self, *args, **kwargs):
        self.stdout.write("🚀 Запуск консольного менеджера задач...")
        repo = TaskRepository()

        while True:
            print("\n=== Менеджер задач ===")
            print("1. Добавить задачу")
            print("2. Показать все задачи")
            print("3. Удалить задачу по ID")
            print("4. Рабочие задачи")
            print("5. Учебные задачи")
            print("6. Поиск")
            print("7. Сохранить в JSON и выйти")
            choice = input("Выберите: ").strip()

            try:
                if choice == "1":
                    print("Тип: 1 - Обычная, 2 - Рабочая, 3 - Учебная")
                    ttype = input("Тип: ")
                    title = input("Название: ")
                    desc = input("Описание: ")
                    priority = input("Приоритет (L/M/H): ").upper() or "M"

                    if ttype == "2":
                        proj = input("Проект: ")
                        client = input("Клиент: ")
                        WorkTask.objects.create(
                            title=title, description=desc, priority=priority,
                            project_name=proj, client=client
                        )
                    elif ttype == "3":
                        subj = input("Предмет: ")
                        hours = int(input("Часов: "))
                        LearningTask.objects.create(
                            title=title, description=desc, priority=priority,
                            subject=subj, hours_to_complete=hours
                        )
                    else:
                        Task.objects.create(title=title, description=desc, priority=priority)
                    print("✅ Задача добавлена.")

                elif choice == "2":
                    tasks = repo.get_all()
                    for t in tasks:
                        print(t)
                    if not tasks:
                        print("📭 Нет задач.")

                elif choice == "3":
                    tid = input("ID задачи: ")
                    if not repo.delete(tid):
                        print("❌ Задача не найдена.")

                elif choice == "4":
                    tasks = repo.get_by_type("WorkTask")
                    for t in tasks:
                        print(t)
                    if not tasks:
                        print("📭 Нет рабочих задач.")

                elif choice == "5":
                    tasks = repo.get_by_type("LearningTask")
                    for t in tasks:
                        print(t)
                    if not tasks:
                        print("📭 Нет учебных задач.")

                elif choice == "6":
                    q = input("Поиск: ")
                    tasks = repo.search(q)
                    for t in tasks:
                        print(t)
                    if not tasks:
                        print("📭 Ничего не найдено.")

                elif choice == "7":
                    repo.export_to_json()
                    print("💾 Данные сохранены в tasks.json. До свидания!")
                    break

            except Exception as e:
                print(f"⚠️ Ошибка: {e}")
# Что это:
Это консольное приложение на Django для учёта личных задач с возможностью расширения до веб-интерфейса.

# Основные возможности:

  Добавление задач трёх типов:
  
  — Обычная
  
  — Рабочая (с проектом и клиентом)
  
  — Учебная (с предметом и часами)
  
Просмотр, удаление по уникальному ID

Фильтрация по типу задачи

Поиск по названию, описанию и другим полям

Валидация данных (проверка даты, приоритета и т.д.)

Сохранение всех данных в файл tasks.json при выходе

# Технически:
Используется наследование моделей (Task → WorkTask, LearningTask)

Реализован паттерн Repository для работы с данными

Есть консольный интерфейс через команду Django:

python manage.py console_app

# Как запустить:

# Перейдите в удобную папку (например, Documents)
cd C:\Users\ВашеИмя\Documents

# Клонируйте проект
git clone https://github.com/eLeCtRoB0y/task_manager_django.git

# Перейдите в папку проекта
cd task_manager_django


# Создаём виртуальное окружение
python -m venv venv

# Активируем (Windows — PowerShell)
.\venv\Scripts\Activate.ps1


# Если PowerShell блокирует скрипты, выполните один раз: 
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Установка зависимостей
pip install -r requirements.txt

# Примените миграции базы данных
python manage.py migrate

# Запустите консольное приложение
python manage.py console_app

Должны увидеть меню.

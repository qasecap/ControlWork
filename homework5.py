import functools

def log_execution(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Функция {func.__name__} вызвана с аргументами {args}")

        result = func(*args, **kwargs)
        print(f"Результат: {result}")

        print("Функция завершена")
        return result

    return wrapper

def require_admin(func):
    @functools.wraps(func)
    def wrapper(user, *args, **kwargs):
        if hasattr(user, 'role') and user.role == "admin":
            return func(user, *args, **kwargs)
        else:
            print(f"Доступ запрещён{user.name} (роль: {user.role})")
            return None
    return wrapper

class User:
    def __init__(self, name, role):
        self.name = name
        self.role = role

@log_execution
def add_movie_to_list(title, year):
    return f"Фильм '{title}' ({year} г.) добавлен"

@require_admin
@log_execution
def delete_movie_record(user, movie_title):
    print(f"Запись о фильме '{movie_title}' успешно удалена из системы.")

print("--- Тест 1 ---")
add_movie_to_list("Рай под ногами матерей", 2024)

print("\n--- Тест2 ---")
admin_user = User("Акылбек", "admin")
regular_user = User("Аскар", "user")

print("Попытка админа:")
delete_movie_record(admin_user, "Курманжан Датка")

print("\nПопытка обычного пользователя:")
delete_movie_record(regular_user, "Белый пароход")
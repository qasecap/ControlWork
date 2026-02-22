class Movie:
    def __init__(self, title, duration):
        self.title = title
        self.duration = duration

    def __str__(self):
        return f"{self.title} ({self.duration} мин)"

    def __add__(self, other):
        if isinstance(other, Movie):
            return self.duration + other.duration
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Movie):
            return self.title == other.title and self.duration == other.duration
        return False

class Library:
    def __init__(self, movies):
        self.movies = movies

    def __getitem__(self, index):
        return self.movies[index]

    def __len__(self):
        return len(self.movies)

    def __str__(self):
        result = "Список фильмов в библиотеке:\n"
        for i, movie in enumerate(self.movies, 1):
            result += f"{i}. {movie}\n"
        return result.strip()

class User:
    def __init__(self, name, library):
        self.name = name
        self.library = library

    def __call__(self):
        print(f"Пользователь {self.name} начал просмотр фильмов...")

    def __str__(self):
        return f"Пользователь: {self.name} | Фильмов в списке: {len(self.library)}"

m1 = Movie("Курманжан Датка", 135)
m2 = Movie("Рай под ногами матерей", 137)
m3 = Movie("Белый пароход", 100)

my_library = Library([m1, m2, m3])

user = User("Акылбек", my_library)

# print(m1)
#
# total_time = m1 + m2
# print(f"Общая длительность двух фильмов: {total_time} мин")
#
# print(f"Всего фильмов: {len(my_library)}")
# print(f"Второй фильм в списке: {my_library[1]}")
#
# print(my_library)

print(user)
user()
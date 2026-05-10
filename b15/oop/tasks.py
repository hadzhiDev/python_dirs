# Библиотека

# Сделай базовый класс Book (title, author, year).
# От него унаследуй:
# EBook (добавь file_size и метод download)
# AudioBook (добавь duration и метод play)

# Создай список разных книг и пройди по нему циклом, вызывая их методы.


class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def get_info(self):
        print(f"{self.title}, {self.author}, {self.year}")


class EBook(Book):
    def __init__(self, title, author, year, file_size):
        super().__init__(title, author, year)
        self.file_size = file_size

    def download(self):
        super().get_info()
        print(f"Скачивается {self.title} размером {self.file_size} МБ")


class AudioBook(Book):
    def __init__(self, title, author, year, duration):
        super().__init__(title, author, year)
        self.duration = duration

    def play(self):
        super().get_info()
        print(f"Проигрывается аудиокнига {self.title} длительностью {self.duration} минут")


ebook1 = EBook("Red head", "Pushkin", 1919, 10)
# ebook1.download()

audio_book1 = AudioBook("War and Peace", "Tolstoy", 1850, 600)
# audio_book1.play()


print(hasattr(ebook1, 'download'))
print(getattr(audio_book1, 'duration'))


setattr(ebook1, 'download', 15)
print(getattr(ebook1, 'download'))


delattr(audio_book1, 'duration')
print(hasattr(audio_book1, 'duration'))


print(isinstance(ebook1, AudioBook))
print(issubclass(EBook, Book))
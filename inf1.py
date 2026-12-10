
# Итоговая практическая работа № 9. Библиотека
import os


# Каталог лежит в той же папке, что и программа.
FILE_NAME = os.path.join(os.path.dirname(__file__), "books.txt")


def load_books():
    # exists() проверяет, есть ли файл каталога.
    if not os.path.exists(FILE_NAME):
        return []

    books = []
    with open(FILE_NAME, "r", encoding="utf-8") as file:
        for line in file:
            # В файле одна строка на книгу, поля разделены знаком |.
            book_id, title, author, year, total, issued = line.rstrip("\n").split("|")
            books.append({
                "id": int(book_id), "title": title, "author": author,
                "year": int(year), "total": int(total), "issued": int(issued)
            })
    return books


def save_books(books):
    # Сначала пишем во временный файл, чтобы сохранить каталог при ошибке записи.
    temp_name = FILE_NAME + ".tmp.txt"
    with open(temp_name, "w", encoding="utf-8") as file:
        for book in books:
            file.write(f'{book["id"]}|{book["title"]}|{book["author"]}|'
                       f'{book["year"]}|{book["total"]}|{book["issued"]}\n')
    os.replace(temp_name, FILE_NAME)


def read_number(prompt, minimum):
    while True:
        text = input(prompt).strip()  # strip() убирает пробелы по краям.
        # isdecimal() проверяет, что введены только цифры.
        if text.isdecimal():
            number = int(text)
            if number >= minimum:
                return number
        print(f"Введите целое число от {minimum}.")


def read_text(prompt):
    while True:
        value = input(prompt).strip()
        if value and "|" not in value:
            return value
        print("Введите текст без знака |.")


def show_books(books):
    if not books:
        print("Книг нет.")
    for book in books:
        free = book["total"] - book["issued"]
        print(f'{book["id"]}. {book["title"]} — {book["author"]}, {book["year"]}. '
              f'Всего: {book["total"]}, выдано: {book["issued"]}, свободно: {free}.')


def find_book(books):
    book_id = read_number("Введите ID книги: ", 1)
    for book in books:
        if book["id"] == book_id:
            return book
    print("Книга с таким ID не найдена.")
    return None


def search_books(books):
    # Ищем без учёта регистра: «Пушкин» и «пушкин» совпадают.
    query = read_text("Введите часть названия или автора: ").lower()
    found = []
    for book in books:
        if query in book["title"].lower() or query in book["author"].lower():
            found.append(book)
    show_books(found)


def edit_details(book):
    book["title"] = read_text("Название: ")
    book["author"] = read_text("Автор: ")
    book["year"] = read_number("Год: ", 1)
    # Общее число экземпляров должно покрывать уже выданные.
    book["total"] = read_number("Всего экземпляров: ", book["issued"])


def add_book(books):
    # Новый ID на единицу больше самого большого ID в каталоге.
    book_id = 1
    for book in books:
        if book["id"] >= book_id:
            book_id = book["id"] + 1
    book = {"id": book_id, "issued": 0}
    edit_details(book)
    books.append(book)


def show_stats(books):
    total = 0
    issued = 0
    for book in books:
        total += book["total"]
        issued += book["issued"]
    print(f"Наименований: {len(books)}")
    print(f"Всего экземпляров: {total}")
    print(f"Выдано: {issued}")
    print(f"Свободно: {total - issued}")


def main():
    books = load_books()
    while True:
        print("\nБиблиотека")
        print("1. Показать все книги")
        print("2. Добавить книгу")
        print("3. Найти по фрагменту названия или автора")
        print("4. Изменить книгу")
        print("5. Удалить книгу")
        print("6. Выдать экземпляры")
        print("7. Принять возврат")
        print("8. Статистика")
        print("9. Выход")
        choice = input("Выберите пункт: ").strip()

        if choice == "1":
            show_books(books)
        elif choice == "2":
            add_book(books)
            save_books(books)
            print("Книга добавлена.")
        elif choice == "3":
            search_books(books)
        elif choice in ("4", "5", "6", "7"):
            # Для этих действий сначала выбираем книгу по её ID.
            book = find_book(books)
            if book is None:
                continue

            if choice == "4":
                print("Введите новые данные книги.")
                edit_details(book)
            elif choice == "5":
                books.remove(book)
            elif choice == "6":
                count = read_number("Сколько экземпляров выдать: ", 1)
                free = book["total"] - book["issued"]
                if count > free:
                    print(f"Недостаточно свободных экземпляров. Свободно: {free}.")
                    continue
                book["issued"] += count
            else:
                count = read_number("Сколько экземпляров вернуть: ", 1)
                if count > book["issued"]:
                    print(f'Нельзя вернуть больше, чем выдано. Выдано: {book["issued"]}.')
                    continue
                book["issued"] -= count

            # После успешного изменения сразу обновляем файл.
            save_books(books)
            print("Изменения сохранены.")
        elif choice == "8":
            show_stats(books)
        elif choice == "9":
            save_books(books)
            print("Каталог сохранён.")
            break
        else:
            print("Выберите число от 1 до 9.")


if __name__ == "__main__":
    main()

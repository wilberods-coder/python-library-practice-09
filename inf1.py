
# Итоговая практическая работа № 9. Библиотека
import os  # import подключает модуль с готовыми функциями.
import csv  # csv читает и записывает поля с заданным разделителем.


# Каталог лежит в той же папке, что и программа.
PUT_K_FAILU = os.path.join(os.path.dirname(__file__), "books.txt")
# Берём папку текущего проэкта в пай и добавляем к пути имя books.txt.

def zagruzit_knigi():  # def задаёт функцию - группу команд для одной задачи.
    # exists() проверяет, есть ли файл каталога.
    if not os.path.exists(PUT_K_FAILU):
        return []  # return отдаёт пустой результат(сипсок)

    spisok_knig = []  # Список хранит записи по порядку.
    with open(PUT_K_FAILU, "r", encoding="utf-8") as fail:
        for stroka in fail:  # for перебирает элементы по одному.
            # В старых записях после ID стоит |, в новых — /.
            if "|" in stroka.split("/", 1)[0]:
                polya = stroka.rstrip("\n").split("|")
            else:
                polya = next(csv.reader([stroka], delimiter="/"))
            id_knigi, nazvanie, avtor, god, vsego, vydano = polya
            spisok_knig.append({  # Словарь хранит пары «ключ - значение».
                "id": int(id_knigi), "title": nazvanie, "author": avtor,
                "year": int(god), "total": int(vsego), "issued": int(vydano)
            })
    return spisok_knig


def sohranit_knigi(spisok_knig):
    # Сначала пишем во временный файл, чтобы сохранить каталог при ошибке записи.
    put_k_vremennomu_failu = PUT_K_FAILU + ".tmp.txt"
    with open(put_k_vremennomu_failu, "w", encoding="utf-8", newline="") as fail:
        zapis = csv.writer(fail, delimiter="/", lineterminator="\n")
        for kniga in spisok_knig:
            zapis.writerow([
                kniga["id"], kniga["title"], kniga["author"],
                kniga["year"], kniga["total"], kniga["issued"]
            ])
    os.replace(put_k_vremennomu_failu, PUT_K_FAILU)

# Параметры функции — вопрос vopros и минимальное число min_chislo.
def vvesti_chislo(vopros, min_chislo):
    while True:
        tekst = input(vopros).strip()  # strip() убирает пробелы по краям.
        # isdecimal() проверяет, что введены только цифры.
        if tekst.isdecimal():
            chislo = int(tekst)
            if chislo >= min_chislo:
                return chislo
        print(f"Введите целое число от {min_chislo}.")


def vvesti_tekst(vopros):
    while True:
        otvet = input(vopros).strip()# убирает пробелы и символы
        if otvet:
            return otvet
        print("Введите текст.")


def pokazat_knigi(spisok_knig):
    if not spisok_knig:
        print("Книг нет.")
    for kniga in spisok_knig:
        svobodno = kniga["total"] - kniga["issued"]
        print(f'{kniga["id"]}. {kniga["title"]} — {kniga["author"]}, {kniga["year"]}. '
              f'Всего: {kniga["total"]}, выдано: {kniga["issued"]}, свободно: {svobodno}.')


def naiti_knigu_po_id(spisok_knig):
    id_knigi = vvesti_chislo("Введите ID книги: ", 1)
    for kniga in spisok_knig:
        if kniga["id"] == id_knigi:  # == проверяет, равны ли значения.
            return kniga
    print("Книга с таким ID не найдена.")
    return None  # None означает, что результата нет.


def naiti_po_fragmentu(spisok_knig):
    # Ищем без учёта регистра: «Пушкин» и «пушкин» совпадают.
    fragment = vvesti_tekst("Введите часть названия или автора: ").lower()
    naidennye_knigi = []
    for kniga in spisok_knig:
        if fragment in kniga["title"].lower() or fragment in kniga["author"].lower():
            naidennye_knigi.append(kniga)
    pokazat_knigi(naidennye_knigi)


def zapolnit_dannye(kniga):
    kniga["title"] = vvesti_tekst("Название: ")
    kniga["author"] = vvesti_tekst("Автор: ")
    kniga["year"] = vvesti_chislo("Год: ", 1)
    # Общее число экземпляров должно покрывать уже выданные.
    kniga["total"] = vvesti_chislo("Всего экземпляров: ", kniga["issued"])


def dobavit_knigu(spisok_knig):
    # Новый ID на единицу больше самого большого ID в каталоге.
    id_knigi = 1
    for kniga in spisok_knig:
        if kniga["id"] >= id_knigi:
            id_knigi = kniga["id"] + 1
    kniga = {"id": id_knigi, "issued": 0}  # «id» — ключ, id_knigi — его значение.
    zapolnit_dannye(kniga)
    spisok_knig.append(kniga)  # append() добавляет элемент в конец списка.


def pokazat_statistiku(spisok_knig):
    vsego = 0
    vydano = 0
    for kniga in spisok_knig:
        vsego += kniga["total"]  # += прибавляет число к текущему значению.
        vydano += kniga["issued"]
    print(f"Наименований: {len(spisok_knig)}")  # f-строка подставляет значения в текст.
    print(f"Всего экземпляров: {vsego}")
    print(f"Выдано: {vydano}")
    print(f"Свободно: {vsego - vydano}")


def glavnoe_menu():
    spisok_knig = zagruzit_knigi()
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
        punkt_menu = input("Выберите пункт: ").strip()
        # if проверяет условие, elif пробует следующий вариант.
        if punkt_menu == "1":
            pokazat_knigi(spisok_knig)
        elif punkt_menu == "2":
            dobavit_knigu(spisok_knig)
            sohranit_knigi(spisok_knig)
            print("Книга добавлена.")
        elif punkt_menu == "3":
            naiti_po_fragmentu(spisok_knig)
        elif punkt_menu in ("4", "5", "6", "7"):  # Кортеж содержит варианты выбора.
            # Для этих действий сначала выбираем книгу по её ID.
            kniga = naiti_knigu_po_id(spisok_knig)
            if kniga is None:
                continue  # Переходит к следующему проходу цикла.

            if punkt_menu == "4":
                print("Введите новые данные книги.")
                zapolnit_dannye(kniga)
            elif punkt_menu == "5":
                spisok_knig.remove(kniga)  # remove() удаляет указанный элемент списка.
            elif punkt_menu == "6":
                kolichestvo = vvesti_chislo("Сколько экземпляров выдать: ", 1)
                svobodno = kniga["total"] - kniga["issued"]
                if kolichestvo > svobodno:
                    print(f"Недостаточно свободных экземпляров. Свободно: {svobodno}.")
                    continue
                kniga["issued"] += kolichestvo
            else:
                kolichestvo = vvesti_chislo("Сколько экземпляров вернуть: ", 1)
                if kolichestvo > kniga["issued"]:
                    print(f'Нельзя вернуть больше, чем выдано. Выдано: {kniga["issued"]}.')
                    continue
                kniga["issued"] -= kolichestvo

            # После успешного изменения сразу обновляем файл.
            sohranit_knigi(spisok_knig)
            print("Изменения сохранены.")
        elif punkt_menu == "8":
            pokazat_statistiku(spisok_knig)
        elif punkt_menu == "9":
            sohranit_knigi(spisok_knig)
            print("Каталог сохранён.")
            break
        else:
            print("Выберите число от 1 до 9.")

# Запускаем главное меню.
glavnoe_menu()

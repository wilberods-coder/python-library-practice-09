
# итоговая практическая работа 9 библиотека
import os  # нужен для путей и файлов

RAZDELITEL = ";"  # этим знаком разделяем поля

# каталог лежит рядом с программой
PUT_K_FAILU = os.path.join(os.path.dirname(__file__), "books.txt")
# Берём папку текущего проэкта в пай и добавляем к пути имя books.txt.

def zagruzit_knigi():  # def задаёт функцию - группу команд для одной задачи.
    # проверяем есть ли файл
    if not os.path.exists(PUT_K_FAILU):
        return []  # return отдаёт пустой результат(сипсок)

    spisok_knig = []  # сюда складываем прочитанные книги
    with open(PUT_K_FAILU, "r", encoding="utf-8") as fail:  # r это режим чтения
        for stroka in fail:  # читаем файл по строкам
            # rstrip убирает перенос а split делит строку на шесть полей
            id_knigi, nazvanie, avtor, god, vsego, vydano = stroka.rstrip("\n").split(RAZDELITEL)
            # из файла всё приходит текстом поэтому числа переводим через int
            spisok_knig.append({  # Словарь хранит пары «ключ - значение».
                "id": int(id_knigi), "title": nazvanie, "author": avtor,
                "year": int(god), "total": int(vsego), "issued": int(vydano)
            })
    return spisok_knig


def sohranit_knigi(spisok_knig):
    # сначала пишем во временный файл чтобы старый каталог остался если запись прервётся
    put_k_vremennomu_failu = PUT_K_FAILU + ".tmp.txt"
    with open(put_k_vremennomu_failu, "w", encoding="utf-8") as fail:
        for kniga in spisok_knig:
            polya = [
                kniga["id"], kniga["title"], kniga["author"],
                kniga["year"], kniga["total"], kniga["issued"]
            ]
            # map делает поля текстом а join соединяет их через разделитель
            fail.write(RAZDELITEL.join(map(str, polya)) + "\n")
    os.replace(put_k_vremennomu_failu, PUT_K_FAILU)  # заменяем файл когда всё записали

# vopros это вопрос а min_chislo это минимум
def vvesti_chislo(vopros, min_chislo):
    while True:
        tekst = input(vopros).strip()  # убираем пробелы по краям
        # проверяем что ответ только из цифр
        if tekst.isdecimal():
            chislo = int(tekst)
            if chislo >= min_chislo:  # число подходит если оно не меньше минимума
                return chislo
        print(f"Введите целое число от {min_chislo}.")


def vvesti_tekst(vopros):
    while True:
        otvet = input(vopros).strip()# убирает пробелы и символы
        # разделитель внутри названия потом собьёт чтение полей
        if otvet and RAZDELITEL not in otvet:
            return otvet
        print(f"Введите текст без знака «{RAZDELITEL}».")


def pokazat_knigi(spisok_knig):
    if not spisok_knig:
        print("Книг нет.")
    for kniga in spisok_knig:
        svobodno = kniga["total"] - kniga["issued"]  # свободные это все экземпляры минус выданные
        print(f'{kniga["id"]}. {kniga["title"]} — {kniga["author"]}, {kniga["year"]}. '
              f'Всего: {kniga["total"]}, выдано: {kniga["issued"]}, свободно: {svobodno}.')


def naiti_knigu_po_id(spisok_knig):
    # запоминаем число чтобы дальше сравнить его с ID каждой книги
    id_knigi = vvesti_chislo("Введите ID книги: ", 1)
    for kniga in spisok_knig:
        if kniga["id"] == id_knigi:  # сравниваем два ID
            return kniga  # отдаём найденный словарь и сразу заканчиваем поиск
    print("Книга с таким ID не найдена.")
    return None  # None значит книгу не нашли


def naiti_po_fragmentu(spisok_knig):
    # Пушкин и пушкин совпадают при поиске
    fragment = vvesti_tekst("Введите часть названия или автора: ").lower()
    naidennye_knigi = [] # пустой список куда попадут найд. книги
    for kniga in spisok_knig:
        # or даёт совпадение если кусок есть в названии или в имени автора
        if fragment in kniga["title"].lower() or fragment in kniga["author"].lower():
            #как работает всё изи ПУШ -≥ пуш в нижний регистр
            naidennye_knigi.append(kniga)
    pokazat_knigi(naidennye_knigi)# тут легко вывод книги


def zapolnit_dannye(kniga):
    kniga["title"] = vvesti_tekst("Название: ")
    kniga["author"] = vvesti_tekst("Автор: ")
    kniga["year"] = vvesti_chislo("Год: ", 1)
    # всего должно быть хотя бы столько сколько уже выдали
    kniga["total"] = vvesti_chislo("Всего экземпляров: ", kniga["issued"])


def dobavit_knigu(spisok_knig):
    # берём самый большой ID и прибавляем 1
    id_knigi = 1  # если список пуст то первая книга получит ID 1
    for kniga in spisok_knig:
        if kniga["id"] >= id_knigi:
            id_knigi = kniga["id"] + 1
    kniga = {"id": id_knigi, "issued": 0}  # «id» - ключ, id_knigi - его значение.
    zapolnit_dannye(kniga)
    spisok_knig.append(kniga)  # добавляем книгу в список


def pokazat_statistiku(spisok_knig):
    vsego = 0
    vydano = 0
    for kniga in spisok_knig:
        vsego += kniga["total"]  # прибавляем экземпляры этой книги
        vydano += kniga["issued"]
    print(f"Наименований: {len(spisok_knig)}")  # len считает книги а f подставляет число в текст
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
        # if проверяет выбор а elif смотрит следующий вариант
        if punkt_menu == "1":
            pokazat_knigi(spisok_knig)
        elif punkt_menu == "2":
            dobavit_knigu(spisok_knig)
            sohranit_knigi(spisok_knig)
            print("Книга добавлена.")
        elif punkt_menu == "3":
            naiti_po_fragmentu(spisok_knig)
        elif punkt_menu in ("4", "5", "6", "7"):  # тут кортеж с пунктами от 4 до 7
            # сначала ищем книгу по ID
            kniga = naiti_knigu_po_id(spisok_knig)
            if kniga is None:
                continue  # снова показываем меню

            if punkt_menu == "4":
                print("Введите новые данные книги.")
                # меняем поля в том же словаре который лежит в списке
                zapolnit_dannye(kniga)
            elif punkt_menu == "5":
                spisok_knig.remove(kniga)  # убираем книгу из списка
            elif punkt_menu == "6":
                kolichestvo = vvesti_chislo("Сколько экземпляров выдать: ", 1)
                svobodno = kniga["total"] - kniga["issued"]
                if kolichestvo > svobodno:
                    print(f"Недостаточно свободных экземпляров. Свободно: {svobodno}.")
                    continue  # идём в меню чтобы не менять число выданных
                # выдача прибавляет число к выданным и свободных становится меньше
                kniga["issued"] += kolichestvo
            else:
                kolichestvo = vvesti_chislo("Сколько экземпляров вернуть: ", 1)
                if kolichestvo > kniga["issued"]:
                    print(f'Нельзя вернуть больше, чем выдано. Выдано: {kniga["issued"]}.')
                    continue  # идём в меню чтобы не получить минус в выданных
                # при возврате вычитаем число из выданных и свободных становится больше
                kniga["issued"] -= kolichestvo

            # сразу пишем изменения в файл
            sohranit_knigi(spisok_knig)
            print("Изменения сохранены.")
        elif punkt_menu == "8":
            pokazat_statistiku(spisok_knig)
        elif punkt_menu == "9":
            sohranit_knigi(spisok_knig)  # перед выходом ещё раз записываем весь список
            print("Каталог сохранён.")
            break
        else:
            print("Выберите число от 1 до 9.")

#главное меню.
glavnoe_menu()

from PySide6.QtSql import QSqlDatabase, QSqlQuery

def create_connection():
    db = QSqlDatabase.addDatabase("QSQLITE")
    db.setDatabaseName("manga_publishing.db")

    if not db.open():
        print("Не удалось подключиться к базе данных.")
        return False

    print("Соединение с базой данных успешно установлено.")
    return True

def create_journals_table():
    query = QSqlQuery()
    if not query.exec("""
        CREATE TABLE IF NOT EXISTS Journals (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            issn TEXT,
            release_period TEXT,
            status TEXT,
            country TEXT NOT NULL,
            age_rating TEXT NOT NULL
        )
    """):
        print(f"Ошибка при создании таблицы 'Journals': {query.lastError().text()}")
        return False

    print("Таблица 'Journals' успешно создана или уже существует.")
    return True

def create_authors_table():
    query = QSqlQuery()
    if not query.exec("""
        CREATE TABLE IF NOT EXISTS Authors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nickname TEXT,
            name TEXT NOT NULL,
            surname TEXT NOT NULL,
            patronymic TEXT,
            country TEXT NOT NULL,
            mail TEXT UNIQUE,
            phone_number TEXT UNIQUE
        )
    """):
        print(f"Ошибка при создании таблицы 'Authors': {query.lastError().text()}")
        return False

    print("Таблица 'Authors' успешно создана или уже существует.")
    return True

def create_manga_table():
    query = QSqlQuery()
    if not query.exec("""
        CREATE TABLE IF NOT EXISTS Manga (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author_id INTEGER NOT NULL,
            journal_id INTEGER,
            status TEXT,
            genres TEXT NOT NULL,
            description TEXT,
            release_date DATE,
            age_rating TEXT NOT NULL,
            FOREIGN KEY (author_id) REFERENCES Authors(id) ON DELETE CASCADE,
            FOREIGN KEY (journal_id) REFERENCES Journals(id) ON DELETE SET NULL
        )
    """):
        print(f"Ошибка при создании таблицы 'Manga': {query.lastError().text()}")
        return False

    print("Таблица 'Manga' успешно создана или уже существует.")
    return True

def create_chapters_table():
    query = QSqlQuery()
    if not query.exec("""
        CREATE TABLE IF NOT EXISTS Chapters (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            manga_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            volume_num INTEGER NOT NULL,
            chapter_num INTEGER NOT NULL,
            release_date DATE,
            status TEXT,
            FOREIGN KEY (manga_id) REFERENCES Manga(id) ON DELETE CASCADE
        )
    """):
        print(f"Ошибка при создании таблицы 'Chapters': {query.lastError().text()}")
        return False

    print("Таблица 'Chapters' успешно создана или уже существует.")
    return True

def create_localizations_table():
    query = QSqlQuery()
    if not query.exec("""
        CREATE TABLE IF NOT EXISTS Localizations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            manga_id INTEGER NOT NULL,
            journal_id INTEGER NOT NULL,
            language TEXT NOT NULL,
            FOREIGN KEY (manga_id) REFERENCES Manga(id) ON DELETE CASCADE,
            FOREIGN KEY (journal_id) REFERENCES Journals(id) ON DELETE CASCADE
        )
    """):
        print(f"Ошибка при создании таблицы 'Localizations': {query.lastError().text()}")
        return False

    print("Таблица 'Localizations' успешно создана или уже существует.")
    return True

def populate_tables():
    query = QSqlQuery()
    if not query.exec("SELECT COUNT(*) FROM Journals"):
        print(f"Ошибка при проверке таблицы 'Journals': {query.lastError().text()}")
        return False

    if query.next() and query.value(0) > 0:
        print("Таблицы уже заполнены. Пропускаем добавление данных.")
        return True

    if not query.exec("BEGIN TRANSACTION"):
        print(f"Ошибка при начале транзакции: {query.lastError().text()}")
        return False

    journals = [
        ("Shonen Jump", "1234-5678", "Еженедельный", "Активен", "Япония", "16+"),
        ("Shojo Beat", "8765-4321", "Ежемесячный", "Активен", "Япония", "12+"),
        ("Seinen Monthly", "2345-6789", "Ежемесячный", "Активен", "Япония", "18+"),
        ("Jump SQ", "3456-7890", "Ежемесячный", "Активен", "Япония", "16+"),
        ("Big Comic", "4567-8901", "Раз в две недели", "Активен", "Япония", "18+"),
        ("LaLa", "5678-9012", "Ежемесячный", "Активен", "Япония", "13+"),
        ("Hana to Yume", "6789-0123", "Дважды в месяц", "Активен", "Япония", "13+"),
        ("Morning", "7890-1234", "Еженедельный", "Активен", "Япония", "18+"),
        ("Evening", "8901-2345", "Еженедельный", "Активен", "Япония", "16+"),
        ("Ultra Jump", "9012-3456", "Ежемесячный", "Активен", "Япония", "18+"),
        ("Comic Beam", "0123-4567", "Ежемесячный", "Активен", "Япония", "16+"),
        ("Young Jump", "1122-3344", "Еженедельный", "Активен", "Япония", "18+"),
        ("Shonen Magazine", "2233-4455", "Еженедельный", "Активен", "Япония", "16+"),
        ("Shonen Sunday", "3344-5566", "Еженедельный", "Активен", "Япония", "16+"),
        ("Comic Zenon", "4455-6677", "Ежемесячный", "Активен", "Япония", "18+"),
        ("Dengeki Daioh", "5566-7788", "Ежемесячный", "Активен", "Япония", "16+"),
        ("Gekkan Shonen Gangan", "6677-8899", "Ежемесячный", "Активен", "Япония", "16+"),
        ("Comic Rex", "7788-9900", "Ежемесячный", "Активен", "Япония", "16+"),
        ("Bessatsu Shonen Magazine", "8899-0011", "Ежемесячный", "Активен", "Япония", "16+"),
        ("Shonen Jump+", "9900-1122", "Онлайн", "Активен", "Япония", "16+"),
        ("Monthly Comic Zero Sum", "0011-2233", "Ежемесячный", "Перерыв", "Япония", "16+"),
        ("Comic Birz", "1122-3344", "Ежемесячный", "Закрыт", "Япония", "18+"),
        ("Ikki", "2233-4455", "Ежемесячный", "Закрыт", "Япония", "18+"),
        ("Shonen Ace", "3344-5566", "Ежемесячный", "Перерыв", "Япония", "16+"),
        ("Comic Flapper", "4455-6677", "Ежемесячный", "Закрыт", "Япония", "16+")
    ]
    for journal in journals:
        query.prepare("""
            INSERT INTO Journals (title, issn, release_period, status, country, age_rating)
            VALUES (:title, :issn, :release_period, :status, :country, :age_rating)
        """)
        query.bindValue(":title", journal[0])
        query.bindValue(":issn", journal[1])
        query.bindValue(":release_period", journal[2])
        query.bindValue(":status", journal[3])
        query.bindValue(":country", journal[4])
        query.bindValue(":age_rating", journal[5])
        if not query.exec():
            print(f"Ошибка при добавлении журнала: {query.lastError().text()}")
            query.exec("ROLLBACK")
            return False

    authors = [
        ("Oda", "Eiichiro", "Oda", None, "Япония", "oda@example.com", "+81123456789"),
        ("Takeuchi", "Naoko", "Takeuchi", None, "Япония", "takeuchi@example.com", "+81987654321"),
        ("Murakami", "Haruki", "Murakami", None, "Япония", "murakami@example.com", "+81345678901"),
        ("Toriyama", "Akira", "Toriyama", None, "Япония", "toriyama@example.com", "+81456789012"),
        ("Kishimoto", "Masashi", "Kishimoto", None, "Япония", "kishimoto@example.com", "+81567890123"),
        ("Arakawa", "Hiromu", "Arakawa", None, "Япония", "arakawa@example.com", "+81678901234"),
        ("Tezuka", "Osamu", "Tezuka", None, "Япония", "tezuka@example.com", "+81789012345"),
        ("Urasawa", "Naoki", "Urasawa", None, "Япония", "urasawa@example.com", "+81890123456"),
        ("Inoue", "Takehiko", "Inoue", None, "Япония", "inoue@example.com", "+81901234567"),
        ("Miura", "Kentaro", "Miura", None, "Япония", "miura@example.com", "+81012345678"),
        ("CLAMP", "Nanase", "Ohkawa", None, "Япония", "clamp@example.com", "+81111222333"),
        ("Fujimoto", "Tatsuki", "Fujimoto", None, "Япония", "fujimoto@example.com", "+81222333444"),
        ("Isayama", "Hajime", "Isayama", None, "Япония", "isayama@example.com", "+81333444555"),
        ("Oima", "Yoshitoki", "Oima", None, "Япония", "oima@example.com", "+81444555666"),
        ("Asano", "Inio", "Asano", None, "Япония", "asano@example.com", "+81555666777"),
        ("Shirow", "Masamune", "Shirow", None, "Япония", "shirow@example.com", "+81666777888"),
        ("Takahashi", "Rumiko", "Takahashi", None, "Япония", "takahashi@example.com", "+81777888999"),
        ("Matsumoto", "Leiji", "Matsumoto", None, "Япония", "matsumoto@example.com", "+81888999000"),
        ("Nagai", "Go", "Nagai", None, "Япония", "nagai@example.com", "+81999000111"),
        ("Otomo", "Katsuhiro", "Otomo", None, "Япония", "otomo@example.com", "+81000111222")
    ]
    for author in authors:
        query.prepare("""
            INSERT INTO Authors (nickname, name, surname, patronymic, country, mail, phone_number)
            VALUES (:nickname, :name, :surname, :patronymic, :country, :mail, :phone_number)
        """)
        query.bindValue(":nickname", author[0])
        query.bindValue(":name", author[1])
        query.bindValue(":surname", author[2])
        query.bindValue(":patronymic", author[3])
        query.bindValue(":country", author[4])
        query.bindValue(":mail", author[5])
        query.bindValue(":phone_number", author[6])
        if not query.exec():
            print(f"Ошибка при добавлении автора: {query.lastError().text()}")
            query.exec("ROLLBACK")
            return False

    manga_list = [
        ("One Piece", 1, 1, "выпускается", "сёнен, приключения", "Пираты ищут сокровище", "1997-07-22", "16+"),
        ("Sailor Moon", 2, 2, "завершено", "сёдзё, махо-сёдзё", "Девочки-воины защищают мир", "1991-12-28", "12+"),
        ("Norwegian Wood", 3, 2, "ваншот", "романтика, драма", "История взросления", "1987-09-04", "18+"),
        ("Dragon Ball", 4, 1, "завершено", "сёнен, боевик", "Приключения Гоку", "1984-11-20", "16+"),
        ("Naruto", 5, 1, "завершено", "сёнен, ниндзя", "История ниндзя-изгоя", "1999-09-21", "16+"),
        ("Fullmetal Alchemist", 6, 4, "завершено", "сёнен, фэнтези", "Братья ищут философский камень", "2001-07-12", "16+"),
        ("Astro Boy", 7, 2, "завершено", "сёнен, научная фантастика", "Приключения робота-мальчика", "1952-04-03", "12+"),
        ("Monster", 8, 8, "завершено", "сэйнэн, триллер", "Врач преследует бывшего пациента", "1994-12-05", "18+"),
        ("Slam Dunk", 9, 1, "завершено", "сёнен, спорт", "Школьная баскетбольная команда", "1990-10-01", "16+"),
        ("Berserk", 10, 10, "выпускается", "сэйнэн, фэнтези", "Мрачное фэнтези о воине Гатсе", "1989-08-25", "18+"),
        ("Cardcaptor Sakura", 11, 6, "завершено", "сёдзё, махо-сёдзё", "Девочка ловит магические карты", "1996-05-03", "12+"),
        ("Chainsaw Man", 12, 1, "выпускается", "сёнен, ужасы", "Юноша с бензопилой вместо головы", "2018-12-03", "18+"),
        ("Attack on Titan", 13, 1, "завершено", "сёнен, постапокалипсис", "Люди против гигантских титанов", "2009-09-09", "18+"),
        ("A Silent Voice", 14, 4, "ваншот", "сёдзё, драма", "История искупления и дружбы", "2013-08-07", "16+"),
        ("Goodnight Punpun", 15, 1, "завершено", "сэйнэн, драма", "Жизнь мальчика Пунпуна", "2007-03-15", "18+"),
        ("Ghost in the Shell", 16, 5, "завершено", "сэйнэн, киберпанк", "Киберполиция будущего", "1989-04-22", "18+"),
        ("Inuyasha", 17, 2, "завершено", "сёнен, фэнтези", "Путешествие во времени и демоны", "1996-11-13", "16+"),
        ("Space Battleship Yamato", 18, 6, "завершено", "сэйнэн, космос", "Спасение Земли на космическом корабле", "1974-10-06", "16+"),
        ("Devilman", 19, 7, "завершено", "сёнен, ужасы", "Юноша сливается с демоном", "1972-06-11", "18+"),
        ("Akira", 20, 8, "завершено", "сэйнэн, киберпанк", "Постапокалиптический Нео-Токио", "1982-12-06", "18+"),
        ("The Gods Lie", 2, 1, "ваншот", "драма, повседневность", "История летней дружбы", "2015-06-19", "16+"),
        ("All You Need Is Kill", 2, 1, "ваншот", "фантастика, боевик", "Солдат в петле времени", "2014-01-10", "18+"),
        ("Solanin", 2, 2, "ваншот", "драма, музыка", "Молодые люди и их мечты", "2005-04-28", "16+"),
        ("Onward Towards Our Noble Deaths", 4, 2, "ваншот", "история, война", "Японские солдаты во Второй мировой", "1973-09-30", "18+"),
        ("The Walking Man", 5, 2, "ваншот", "повседневность, сэйнэн", "Прогулки и размышления", "1990-11-22", "16+")
    ]
    for manga in manga_list:
        query.prepare("""
            INSERT INTO Manga (title, author_id, journal_id, status, genres, description, release_date, age_rating)
            VALUES (:title, :author_id, :journal_id, :status, :genres, :description, :release_date, :age_rating)
        """)
        query.bindValue(":title", manga[0])
        query.bindValue(":author_id", manga[1])
        query.bindValue(":journal_id", manga[2] if manga[2] else None)
        query.bindValue(":status", manga[3])
        query.bindValue(":genres", manga[4])
        query.bindValue(":description", manga[5])
        query.bindValue(":release_date", manga[6])
        query.bindValue(":age_rating", manga[7])
        if not query.exec():
            print(f"Ошибка при добавлении манги: {query.lastError().text()}")
            query.exec("ROLLBACK")
            return False

    chapters = [
        (1, "Romance Dawn", 1, 1, "1997-07-22", "выпущена"),
        (1, "Straw Hat Luffy", 1, 2, "1997-07-29", "выпущена"),
        (2, "Usagi - Sailor Moon", 1, 1, "1992-02-03", "выпущена"),
        (2, "Ami - Sailor Mercury", 1, 2, "1992-02-10", "выпущена"),
        (4, "Bulma and Son Goku", 1, 1, "1984-11-20", "выпущена"),
        (4, "The Emperor's Quest", 1, 2, "1984-11-27", "выпущена"),
        (5, "Uzumaki Naruto", 1, 1, "1999-09-21", "выпущена"),
        (5, "Konohamaru", 1, 2, "1999-09-28", "выпущена"),
        (6, "The Two Alchemists", 1, 1, "2001-07-12", "выпущена"),
        (6, "The Price of Life", 1, 2, "2001-07-19", "выпущена"),
        (8, "The Nameless Monster", 1, 1, "1994-12-05", "выпущена"),
        (8, "The Baby's Depths", 1, 2, "1994-12-12", "выпущена"),
        (10, "The Black Swordsman", 1, 1, "1989-08-25", "выпущена"),
        (10, "The Brand", 1, 2, "1989-09-01", "выпущена"),
        (12, "Dog & Chainsaw", 1, 1, "2018-12-03", "выпущена"),
        (12, "Chainsaw vs. Bat", 1, 2, "2018-12-10", "выпущена"),
        (13, "To You, 2000 Years From Now", 1, 1, "2009-09-09", "выпущена"),
        (13, "That Day", 1, 2, "2009-09-16", "выпущена"),
        (17, "The Accursed Youth", 1, 1, "1996-11-13", "выпущена"),
        (20, "Tetsuo", 1, 1, "1982-12-06", "выпущена")
    ]
    for chapter in chapters:
        query.prepare("""
            INSERT INTO Chapters (manga_id, title, volume_num, chapter_num, release_date, status)
            VALUES (:manga_id, :title, :volume_num, :chapter_num, :release_date, :status)
        """)
        query.bindValue(":manga_id", chapter[0])
        query.bindValue(":title", chapter[1])
        query.bindValue(":volume_num", chapter[2])
        query.bindValue(":chapter_num", chapter[3])
        query.bindValue(":release_date", chapter[4])
        query.bindValue(":status", chapter[5])
        if not query.exec():
            print(f"Ошибка при добавлении главы: {query.lastError().text()}")
            query.exec("ROLLBACK")
            return False

    localizations = [
        (1, 1, "Английский"),
        (1, 1, "Русский"),
        (2, 2, "Английский"),
        (2, 2, "Русский"),
        (4, 1, "Английский"),
        (4, 1, "Русский"),
        (5, 1, "Английский"),
        (5, 1, "Русский"),
        (6, 4, "Английский"),
        (6, 4, "Русский"),
        (8, 8, "Английский"),
        (8, 8, "Русский"),
        (10, 10, "Английский"),
        (10, 10, "Русский"),
        (12, 1, "Английский"),
        (12, 1, "Русский"),
        (13, 12, "Английский"),
        (13, 12, "Русский"),
        (17, 2, "Английский"),
        (20, 3, "Английский")
    ]
    for loc in localizations:
        query.prepare("""
            INSERT INTO Localizations (manga_id, journal_id, language)
            VALUES (:manga_id, :journal_id, :language)
        """)
        query.bindValue(":manga_id", loc[0])
        query.bindValue(":journal_id", loc[1] if loc[1] else None)
        query.bindValue(":language", loc[2])
        if not query.exec():
            print(f"Ошибка при добавлении локализации: {query.lastError().text()}")
            query.exec("ROLLBACK")
            return False

    if not query.exec("COMMIT"):
        print(f"Ошибка при завершении транзакции: {query.lastError().text()}")
        return False

    print("Тестовые данные успешно добавлены.")
    return True

def setup_database():
    if not create_connection():
        return False

    if not create_journals_table():
        return False

    if not create_authors_table():
        return False

    if not create_manga_table():
        return False

    if not create_chapters_table():
        return False

    if not create_localizations_table():
        return False

    if not populate_tables():
        return False

    return True

if __name__ == "__main__":
    if setup_database():
        print("База данных успешно настроена и заполнена.")
    else:
        print("Произошла ошибка при настройке базы данных.")
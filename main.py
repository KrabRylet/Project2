import sys
from PySide6.QtCharts import (QChart, QChartView, QPieSeries)
from PySide6.QtWidgets import (QApplication, QMainWindow, QAbstractItemView,
                               QMessageBox, QComboBox, QPlainTextEdit, QDateEdit, QHeaderView,
                               QVBoxLayout, QWidget, QFileDialog)
from PySide6.QtSql import (QSqlDatabase, QSqlTableModel, QSqlQuery,
                           QSqlRelationalTableModel, QSqlRelation,
                           QSqlRelationalDelegate)
from PySide6.QtGui import QPainter, QBrush, QColor, QFont
from PySide6.QtCore import Qt, QDate
from database import setup_database
from ui_main import Ui_MainWindow
from Chapters_win import Ui_ChaptersWindow
from regJournals import Ui_RegJournals
from redJournals import Ui_RedJournals
from regManga import Ui_RegManga
from redManga import Ui_RedManga
from regAuthor import Ui_RegAuthor
from redAuthor import Ui_RedAuthor
from regLocalizations import Ui_RegLocalizations
from redLocalizations import Ui_RedLocalizations
from regChapters import Ui_RegChapters
from redChapters import Ui_RedChapters

from openpyxl import Workbook
from openpyxl.utils import get_column_letter
from openpyxl.styles import Font
import os
from datetime import datetime


class RedChaptersWindow(QMainWindow, Ui_RegChapters):
    def __init__(self, chapter_id, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.parent = parent
        self.chapter_id = chapter_id


        self.manga_idR = self.manga_id
        self.titleR = self.title
        self.volume_numR = self.volume_num
        self.chapter_numR = self.chapter_num
        self.statusR = self.status
        self.release_dateR = self.release_date
        self.save_chaptersR = self.save_chapters

        self.load_manga_list()
        self.load_chapter_data()

        self.save_chaptersR.clicked.connect(self.update_chapter)

    def load_manga_list(self):
        query = QSqlQuery()
        query.exec("SELECT id, title FROM Manga")
        self.manga_idR.clear()

        while query.next():
            manga_id = query.value("id")
            title = query.value("title")
            self.manga_idR.addItem(title, manga_id)

    def load_chapter_data(self):
        query = QSqlQuery()
        query.prepare("""
            SELECT c.*, m.title as manga_title 
            FROM Chapters c
            JOIN Manga m ON c.manga_id = m.id
            WHERE c.id = :id
        """)
        query.bindValue(":id", self.chapter_id)

        if query.exec() and query.next():

            manga_id = query.value("manga_id")
            index = self.manga_idR.findData(manga_id)
            if index >= 0:
                self.manga_idR.setCurrentIndex(index)

            self.titleR.setText(query.value("title"))
            self.volume_numR.setText(str(query.value("volume_num")))
            self.chapter_numR.setText(str(query.value("chapter_num")))

            status = query.value("status")
            index = self.statusR.findText(status)
            if index >= 0:
                self.statusR.setCurrentIndex(index)

            release_date = QDate.fromString(query.value("release_date"), "yyyy-MM-dd")
            if release_date.isValid():
                self.release_dateR.setDate(release_date)
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось загрузить данные главы: {query.lastError().text()}")
            self.close()

    def update_chapter(self):
        manga_id = self.manga_idR.currentData()
        title = self.titleR.text()
        volume_num = self.volume_numR.text()
        chapter_num = self.chapter_numR.text()
        status = self.statusR.currentText()
        release_date = self.release_dateR.date().toString("yyyy-MM-dd")

        if not manga_id or not title or not volume_num or not chapter_num:
            QMessageBox.warning(self, "Ошибка", "Заполните обязательные поля: Манга, Название, Том и Глава")
            return

        try:
            volume_num = int(volume_num)
            chapter_num = int(chapter_num)
        except ValueError:
            QMessageBox.warning(self, "Ошибка", "Номер тома и главы должны быть числами")
            return

        query = QSqlQuery()
        query.prepare("""
            UPDATE Chapters 
            SET manga_id = :manga_id,
                title = :title,
                volume_num = :volume_num,
                chapter_num = :chapter_num,
                release_date = :release_date,
                status = :status
            WHERE id = :id
        """)
        query.bindValue(":manga_id", manga_id)
        query.bindValue(":title", title)
        query.bindValue(":volume_num", volume_num)
        query.bindValue(":chapter_num", chapter_num)
        query.bindValue(":release_date", release_date)
        query.bindValue(":status", status)
        query.bindValue(":id", self.chapter_id)

        if query.exec():
            QMessageBox.information(self, "Успех", "Глава успешно обновлена!")


            if hasattr(self.parent, 'chapters_model'):
                self.parent.chapters_model.select()


            if hasattr(self.parent, 'chapters_window') and self.parent.chapters_window:
                self.parent.chapters_window.setup_chapters_model()

            self.close()
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось обновить главу: {query.lastError().text()}")


class RegChaptersWindow(QMainWindow, Ui_RegChapters):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.parent = parent

        self.load_manga_list()
        self.save_chapters.clicked.connect(self.add_chapter)

    def load_manga_list(self):
        query = QSqlQuery()
        query.exec("SELECT id, title FROM Manga")
        self.manga_id.clear()

        while query.next():
            manga_id = query.value("id")
            title = query.value("title")
            self.manga_id.addItem(title, manga_id)

    def add_chapter(self):
        manga_id = self.manga_id.currentData()
        title = self.title.text()
        volume_num = self.volume_num.text()
        chapter_num = self.chapter_num.text()
        status = self.status.currentText()
        release_date = self.release_date.date().toString("yyyy-MM-dd")

        if not manga_id or not title or not volume_num or not chapter_num:
            QMessageBox.warning(self, "Ошибка", "Заполните обязательные поля: Манга, Название, Том и Глава")
            return

        try:
            volume_num = int(volume_num)
            chapter_num = int(chapter_num)
        except ValueError:
            QMessageBox.warning(self, "Ошибка", "Номер тома и главы должны быть числами")
            return

        query = QSqlQuery()
        query.prepare("""
            INSERT INTO Chapters (manga_id, title, volume_num, chapter_num, release_date, status)
            VALUES (:manga_id, :title, :volume_num, :chapter_num, :release_date, :status)
        """)
        query.bindValue(":manga_id", manga_id)
        query.bindValue(":title", title)
        query.bindValue(":volume_num", volume_num)
        query.bindValue(":chapter_num", chapter_num)
        query.bindValue(":release_date", release_date)
        query.bindValue(":status", status)

        if query.exec():
            QMessageBox.information(self, "Успех", "Глава успешно добавлена!")


            if hasattr(self.parent, 'chapters_model'):
                self.parent.chapters_model.select()


            if hasattr(self.parent, 'chapters_window') and self.parent.chapters_window:
                self.parent.chapters_window.setup_chapters_model()


            self.close()
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось добавить главу: {query.lastError().text()}")


class ChaptersWindow(QMainWindow, Ui_ChaptersWindow):
    def __init__(self, manga_id, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.manga_id = manga_id
        self.parent = parent

        self.load_manga_data()
        self.setup_chapters_model()

        self.DelChapters.clicked.connect(self.delete_chapter)
        self.RedChapters.clicked.connect(self.open_red_chapters_window)
        self.search_chapters.textChanged.connect(self.filter_chapters)

        self.ExelChapters.clicked.connect(self.export_chapters_to_excel)

        if hasattr(self, 'RegChapters'):
            self.RegChapters.clicked.connect(self.open_reg_chapters_window)

    def export_chapters_to_excel(self):
        try:

            desktop = os.path.join(os.path.join(os.environ['USERPROFILE']), 'Desktop')
            default_path = os.path.join(
                desktop,
                f"chapters_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
            )


            filename, _ = QFileDialog.getSaveFileName(
                self,
                "Экспорт глав в Excel",
                default_path,
                "Excel Files (*.xlsx)"
            )

            if not filename:
                return


            wb = Workbook()
            ws = wb.active
            ws.title = "Chapters"

            headers = []
            for col in range(self.chapters_model.columnCount()):
                header = self.chapters_model.headerData(col, Qt.Horizontal)
                if header:
                    headers.append(header)
                    cell = ws.cell(row=1, column=col + 1, value=header)
                    cell.font = Font(bold=True)

            for row in range(self.chapters_model.rowCount()):
                for col in range(self.chapters_model.columnCount()):
                    index = self.chapters_model.index(row, col)
                    value = self.chapters_model.data(index)
                    ws.cell(row=row + 2, column=col + 1, value=value)

            for i, col in enumerate(ws.columns, 1):
                max_length = 0
                column = get_column_letter(i)
                for cell in col:
                    try:
                        if len(str(cell.value)) > max_length:
                            max_length = len(str(cell.value))
                    except:
                        pass
                adjusted_width = (max_length + 2)
                ws.column_dimensions[column].width = adjusted_width

            wb.save(filename)
            QMessageBox.information(
                self,
                "Экспорт завершен",
                f"Данные успешно экспортированы в:\n{filename}"
            )
        except Exception as e:
            QMessageBox.critical(
                self,
                "Ошибка экспорта",
                f"Не удалось экспортировать данные:\n{str(e)}"
            )
    def filter_chapters(self):
        search_text = self.search_chapters.text().strip()
        if search_text:
            filter_str = f"manga_id = {self.manga_id} AND title LIKE '%{search_text}%'"
            self.chapters_model.setFilter(filter_str)
            self.released_chapters_model.setFilter(
                f"manga_id = {self.manga_id} AND status = 'выпущена' AND title LIKE '%{search_text}%'")
            self.unreleased_chapters_model.setFilter(
                f"manga_id = {self.manga_id} AND status = 'не выпущена' AND title LIKE '%{search_text}%'")
        else:
            self.chapters_model.setFilter(f"manga_id = {self.manga_id}")
            self.released_chapters_model.setFilter(f"manga_id = {self.manga_id} AND status = 'выпущена'")
            self.unreleased_chapters_model.setFilter(f"manga_id = {self.manga_id} AND status = 'не выпущена'")

        self.chapters_model.select()
        self.released_chapters_model.select()
        self.unreleased_chapters_model.select()
    def delete_chapter(self):
        selected_row = self.ChaptersBd.currentIndex().row()
        if selected_row < 0:
            QMessageBox.warning(self, "Ошибка", "Выберите главу для удаления")
            return

        chapter_id = self.chapters_model.record(selected_row).value("id")
        chapter_title = self.chapters_model.record(selected_row).value("title")

        confirm = QMessageBox.question(
            self, "Подтверждение удаления",
            f"Вы уверены, что хотите удалить главу '{chapter_title}'?",
            QMessageBox.Yes | QMessageBox.No
        )

        if confirm == QMessageBox.Yes:
            query = QSqlQuery()
            query.prepare("DELETE FROM Chapters WHERE id = :id")
            query.bindValue(":id", chapter_id)

            if query.exec():
                QMessageBox.information(self, "Успех", "Глава успешно удалена!")
                self.setup_chapters_model()


                if hasattr(self.parent, 'chapters_model'):
                    self.parent.chapters_model.select()
            else:
                QMessageBox.critical(self, "Ошибка",
                                     f"Не удалось удалить главу: {query.lastError().text()}")

    def open_red_chapters_window(self):
        selected_row = self.ChaptersBd.currentIndex().row()
        if selected_row < 0:
            QMessageBox.warning(self, "Ошибка", "Выберите главу для редактирования")
            return

        chapter_id = self.chapters_model.record(selected_row).value("id")
        self.red_chapters_window = RedChaptersWindow(chapter_id, self)
        self.red_chapters_window.show()
    def open_reg_chapters_window(self):
        self.reg_chapters_window = RegChaptersWindow(self)
        self.reg_chapters_window.show()

    def load_manga_data(self):
        query = QSqlQuery()
        query.prepare("SELECT title, description FROM Manga WHERE id = :id")
        query.bindValue(":id", self.manga_id)

        if query.exec() and query.next():
            self.Manga_name.setText(query.value("title"))
            description = query.value("description")
            self.description.setPlainText(description if description else "Описание отсутствует")
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось загрузить данные манги: {query.lastError().text()}")

    def setup_chapters_model(self):
        self.chapters_model = QSqlTableModel(self)
        self.chapters_model.setTable("Chapters")
        self.chapters_model.setFilter(f"manga_id = {self.manga_id}")
        self.chapters_model.select()

        headers = {
            2: "Название",
            3: "Том",
            4: "Глава",
            5: "Дата релиза",
            6: "Статус"
        }

        for col, header in headers.items():
            self.chapters_model.setHeaderData(col, Qt.Horizontal, header)

        self.ChaptersBd.setModel(self.chapters_model)
        self.ChaptersBd.hideColumn(0)
        self.ChaptersBd.hideColumn(1)
        self.ChaptersBd.resizeColumnsToContents()
        self.ChaptersBd.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        self.released_chapters_model = QSqlTableModel(self)
        self.released_chapters_model.setTable("Chapters")
        self.released_chapters_model.setFilter(f"manga_id = {self.manga_id} AND status = 'выпущена'")
        self.released_chapters_model.select()

        headers = {
            2: "Название",
            3: "Том",
            4: "Глава",
            5: "Дата релиза",
            6: "Статус"
        }

        for col, header in headers.items():
            self.released_chapters_model.setHeaderData(col, Qt.Horizontal, header)

        self.Released_ChaptersBd.setModel(self.released_chapters_model)
        self.Released_ChaptersBd.hideColumn(0)
        self.Released_ChaptersBd.hideColumn(1)
        self.Released_ChaptersBd.resizeColumnsToContents()
        self.Released_ChaptersBd.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        self.unreleased_chapters_model = QSqlTableModel(self)
        self.unreleased_chapters_model.setTable("Chapters")
        self.unreleased_chapters_model.setFilter(f"manga_id = {self.manga_id} AND status = 'не выпущена'")
        self.unreleased_chapters_model.select()

        for col, header in headers.items():
            self.unreleased_chapters_model.setHeaderData(col, Qt.Horizontal, header)

        self.Unreleased_chaptersBd.setModel(self.unreleased_chapters_model)
        self.Unreleased_chaptersBd.hideColumn(0)
        self.Unreleased_chaptersBd.hideColumn(1)
        self.Unreleased_chaptersBd.resizeColumnsToContents()
        self.Unreleased_chaptersBd.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)


class RedLocalizationsWindow(QMainWindow, Ui_RedLocalizations):
    def __init__(self, localization_id, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.parent = parent
        self.localization_id = localization_id

        self.load_manga()
        self.load_journals()
        self.load_localization_data()

        self.save_localizationsR.clicked.connect(self.update_localization)

    def load_manga(self):
        query = QSqlQuery()
        query.exec("SELECT id, title FROM Manga")
        self.mangaR.clear()

        while query.next():
            manga_id = query.value("id")
            title = query.value("title")
            self.mangaR.addItem(title, manga_id)

    def load_journals(self):
        query = QSqlQuery()
        query.exec("SELECT id, title FROM Journals")
        self.journalR.clear()

        while query.next():
            journal_id = query.value("id")
            title = query.value("title")
            self.journalR.addItem(title, journal_id)

    def load_localization_data(self):
        query = QSqlQuery()
        query.prepare("SELECT * FROM Localizations WHERE id = :id")
        query.bindValue(":id", self.localization_id)

        if query.exec() and query.next():
            manga_id = query.value("manga_id")
            index = self.mangaR.findData(manga_id)
            if index >= 0:
                self.mangaR.setCurrentIndex(index)

            journal_id = query.value("journal_id")
            if journal_id:
                index = self.journalR.findData(journal_id)
                if index >= 0:
                    self.journalR.setCurrentIndex(index)

            self.languageR.setText(query.value("language"))
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось загрузить данные локализации: {query.lastError().text()}")
            self.close()

    def update_localization(self):
        manga_id = self.mangaR.currentData()
        journal_id = self.journalR.currentData()
        language = self.languageR.text()

        if not manga_id or not language:
            QMessageBox.warning(self, "Ошибка", "Заполните обязательные поля: Манга и Язык")
            return

        query = QSqlQuery()
        query.prepare("""
            UPDATE Localizations
            SET manga_id = :manga_id,
                journal_id = :journal_id,
                language = :language
            WHERE id = :id
        """)
        query.bindValue(":manga_id", manga_id)
        query.bindValue(":journal_id", journal_id if journal_id else None)
        query.bindValue(":language", language)
        query.bindValue(":id", self.localization_id)

        if query.exec():
            QMessageBox.information(self, "Успех", "Локализация успешно обновлена!")
            self.parent.localizations_model.select()
            self.close()
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось обновить локализацию: {query.lastError().text()}")


class RegLocalizationsWindow(QMainWindow, Ui_RegLocalizations):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.parent = parent

        self.load_manga()
        self.load_journals()

        self.save_localizations.clicked.connect(self.add_localization)

    def load_manga(self):
        query = QSqlQuery()
        query.exec("SELECT id, title FROM Manga")
        self.manga.clear()

        while query.next():
            manga_id = query.value("id")
            title = query.value("title")
            self.manga.addItem(title, manga_id)

    def load_journals(self):
        query = QSqlQuery()
        query.exec("SELECT id, title FROM Journals")
        self.journal.clear()

        while query.next():
            journal_id = query.value("id")
            title = query.value("title")
            self.journal.addItem(title, journal_id)

    def add_localization(self):
        manga_id = self.manga.currentData()
        journal_id = self.journal.currentData()
        language = self.language.text()

        if not manga_id or not language:
            QMessageBox.warning(self, "Ошибка", "Заполните обязательные поля: Манга и Язык")
            return

        query = QSqlQuery()
        query.prepare("""
            INSERT INTO Localizations (manga_id, journal_id, language)
            VALUES (:manga_id, :journal_id, :language)
        """)
        query.bindValue(":manga_id", manga_id)
        query.bindValue(":journal_id", journal_id if journal_id else None)
        query.bindValue(":language", language)

        if query.exec():
            QMessageBox.information(self, "Успех", "Локализация успешно добавлена!")
            self.parent.localizations_model.select()
            self.close()
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось добавить локализацию: {query.lastError().text()}")


class RedAuthorWindow(QMainWindow, Ui_RedAuthor):
    def __init__(self, author_id, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.parent = parent
        self.author_id = author_id

        self.load_author_data()
        self.save_authorR.clicked.connect(self.update_author)

    def load_author_data(self):
        query = QSqlQuery()
        query.prepare("SELECT * FROM Authors WHERE id = :id")
        query.bindValue(":id", self.author_id)

        if query.exec() and query.next():
            self.nicknameR.setText(query.value("nickname"))
            self.nameR.setText(query.value("name"))
            self.surnameR.setText(query.value("surname"))
            self.patronymicR.setText(query.value("patronymic") if query.value("patronymic") else "")
            self.countryR.setText(query.value("country") if query.value("country") else "")
            self.mailR.setText(query.value("mail") if query.value("mail") else "")
            self.phone_numberR.setText(query.value("phone_number") if query.value("phone_number") else "")
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось загрузить данные автора: {query.lastError().text()}")
            self.close()

    def update_author(self):
        nickname = self.nicknameR.text()
        name = self.nameR.text()
        surname = self.surnameR.text()
        patronymic = self.patronymicR.text()
        country = self.countryR.text()
        mail = self.mailR.text()
        phone_number = self.phone_numberR.text()

        if not nickname or not name or not surname:
            QMessageBox.warning(self, "Ошибка", "Заполните обязательные поля: Псевдоним, Имя и Фамилия")
            return

        query = QSqlQuery()
        query.prepare("""
            UPDATE Authors
            SET nickname = :nickname,
                name = :name,
                surname = :surname,
                patronymic = :patronymic,
                country = :country,
                mail = :mail,
                phone_number = :phone_number
            WHERE id = :id
        """)
        query.bindValue(":nickname", nickname)
        query.bindValue(":name", name)
        query.bindValue(":surname", surname)
        query.bindValue(":patronymic", patronymic if patronymic else None)
        query.bindValue(":country", country if country else None)
        query.bindValue(":mail", mail if mail else None)
        query.bindValue(":phone_number", phone_number if phone_number else None)
        query.bindValue(":id", self.author_id)

        if query.exec():
            QMessageBox.information(self, "Успех", "Данные автора успешно обновлены!")
            self.parent.authors_model.select()
            self.parent.update_authors_stats()
            self.close()
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось обновить автора: {query.lastError().text()}")


class RegAuthorWindow(QMainWindow, Ui_RegAuthor):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.parent = parent

        self.save_author.clicked.connect(self.add_author)

    def add_author(self):
        nickname = self.nickname.text()
        name = self.name.text()
        surname = self.surname.text()
        patronymic = self.patronymic.text()
        country = self.country.text()
        mail = self.mail.text()
        phone_number = self.phone_number.text()

        if not nickname or not name or not surname:
            QMessageBox.warning(self, "Ошибка", "Заполните обязательные поля: Псевдоним, Имя и Фамилия")
            return

        query = QSqlQuery()
        query.prepare("""
            INSERT INTO Authors (nickname, name, surname, patronymic, country, mail, phone_number)
            VALUES (:nickname, :name, :surname, :patronymic, :country, :mail, :phone_number)
        """)
        query.bindValue(":nickname", nickname)
        query.bindValue(":name", name)
        query.bindValue(":surname", surname)
        query.bindValue(":patronymic", patronymic if patronymic else None)
        query.bindValue(":country", country if country else None)
        query.bindValue(":mail", mail if mail else None)
        query.bindValue(":phone_number", phone_number if phone_number else None)

        if query.exec():
            QMessageBox.information(self, "Успех", "Автор успешно добавлен!")
            self.parent.authors_model.select()
            self.parent.update_authors_stats()
            self.close()
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось добавить автора: {query.lastError().text()}")


class RegJournalsWindow(QMainWindow, Ui_RegJournals):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.parent = parent

        self.save_journal.clicked.connect(self.add_journal)

    def add_journal(self):
        title = self.title.text()
        issn = self.issn.text()
        release_period = self.release_period.currentText()
        status = self.status.currentText()
        country = self.country.text()
        age_rating = self.age_rating.currentText()

        if not title or not country:
            QMessageBox.warning(self, "Ошибка", "Заполните обязательные поля: Название и Страна")
            return

        query = QSqlQuery()
        query.prepare("""
            INSERT INTO Journals (title, issn, release_period, status, country, age_rating)
            VALUES (:title, :issn, :release_period, :status, :country, :age_rating)
        """)
        query.bindValue(":title", title)
        query.bindValue(":issn", issn if issn else None)
        query.bindValue(":release_period", release_period)
        query.bindValue(":status", status)
        query.bindValue(":country", country)
        query.bindValue(":age_rating", age_rating)

        if query.exec():
            QMessageBox.information(self, "Успех", "Журнал успешно добавлен!")
            self.parent.journals_model.select()
            self.parent.update_journals_stats()
            self.close()
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось добавить журнал: {query.lastError().text()}")


class RedJournalsWindow(QMainWindow, Ui_RedJournals):
    def __init__(self, journal_id, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.parent = parent
        self.journal_id = journal_id

        self.load_journal_data()
        self.save_journalR.clicked.connect(self.update_journal)

    def load_journal_data(self):
        query = QSqlQuery()
        query.prepare("SELECT * FROM Journals WHERE id = :id")
        query.bindValue(":id", self.journal_id)

        if query.exec() and query.next():
            self.titleR.setText(query.value("title"))
            self.issnR.setText(query.value("issn"))
            self.release_periodR.setCurrentText(query.value("release_period"))
            self.statusR.setCurrentText(query.value("status"))
            self.countryR.setText(query.value("country"))
            self.age_ratingR.setCurrentText(query.value("age_rating"))
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось загрузить данные журнала: {query.lastError().text()}")
            self.close()

    def update_journal(self):
        title = self.titleR.text()
        issn = self.issnR.text()
        release_period = self.release_periodR.currentText()
        status = self.statusR.currentText()
        country = self.countryR.text()
        age_rating = self.age_ratingR.currentText()

        if not title or not country:
            QMessageBox.warning(self, "Ошибка", "Заполните обязательные поля: Название и Страна")
            return

        query = QSqlQuery()
        query.prepare("""
            UPDATE Journals
            SET title = :title,
                issn = :issn,
                release_period = :release_period,
                status = :status,
                country = :country,
                age_rating = :age_rating
            WHERE id = :id
        """)
        query.bindValue(":title", title)
        query.bindValue(":issn", issn if issn else None)
        query.bindValue(":release_period", release_period)
        query.bindValue(":status", status)
        query.bindValue(":country", country)
        query.bindValue(":age_rating", age_rating)
        query.bindValue(":id", self.journal_id)

        if query.exec():
            QMessageBox.information(self, "Успех", "Данные журнала успешно обновлены!")
            self.parent.journals_model.select()
            self.parent.update_journals_stats()
            self.close()
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось обновить журнал: {query.lastError().text()}")


class RegMangaWindow(QMainWindow, Ui_RegManga):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.parent = parent

        self.load_authors()
        self.load_journals()

        self.save_manga.clicked.connect(self.add_manga)

    def load_authors(self):
        query = QSqlQuery()
        query.exec("SELECT id, name, surname FROM Authors")
        self.author_id.clear()

        while query.next():
            author_id = query.value("id")
            name = query.value("name")
            surname = query.value("surname")
            self.author_id.addItem(f"{name} {surname}", author_id)

    def load_journals(self):
        query = QSqlQuery()
        query.exec("SELECT id, title FROM Journals")
        self.journal_id.clear()

        while query.next():
            journal_id = query.value("id")
            title = query.value("title")
            self.journal_id.addItem(title, journal_id)

    def add_manga(self):
        title = self.title.text()
        author_id = self.author_id.currentData()
        journal_id = self.journal_id.currentData()
        status = self.status.currentText()
        genres = self.genres.text()
        description = self.description.toPlainText()
        release_date = self.release_date.date().toString("yyyy-MM-dd")
        age_rating = self.age_rating.currentText()

        if not title or not author_id:
            QMessageBox.warning(self, "Ошибка", "Заполните обязательные поля: Название и Автор")
            return

        query = QSqlQuery()
        query.prepare("""
            INSERT INTO Manga (title, author_id, journal_id, status, genres,
                             description, release_date, age_rating)
            VALUES (:title, :author_id, :journal_id, :status, :genres,
                   :description, :release_date, :age_rating)
        """)
        query.bindValue(":title", title)
        query.bindValue(":author_id", author_id)
        query.bindValue(":journal_id", journal_id if journal_id else None)
        query.bindValue(":status", status)
        query.bindValue(":genres", genres)
        query.bindValue(":description", description)
        query.bindValue(":release_date", release_date)
        query.bindValue(":age_rating", age_rating)

        if query.exec():
            QMessageBox.information(self, "Успех", "Данные манги успешно обновлены!")
            self.parent.manga_model.select()
            self.parent.upcoming_model.select()
            self.parent.finished_model.select()
            self.parent.vanshot_model.select()
            self.parent.update_manga_stats()
            self.close()
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось добавить мангу: {query.lastError().text()}")


class RedMangaWindow(QMainWindow, Ui_RedManga):
    def __init__(self, manga_id, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.parent = parent
        self.manga_id = manga_id

        self.load_authors()
        self.load_journals()
        self.load_manga_data()

        self.save_mangaR.clicked.connect(self.update_manga)

    def load_authors(self):
        query = QSqlQuery()
        query.exec("SELECT id, name, surname FROM Authors")
        self.author_idR.clear()

        while query.next():
            author_id = query.value("id")
            name = query.value("name")
            surname = query.value("surname")
            self.author_idR.addItem(f"{name} {surname}", author_id)

    def load_journals(self):
        query = QSqlQuery()
        query.exec("SELECT id, title FROM Journals")
        self.journal_idR.clear()

        while query.next():
            journal_id = query.value("id")
            title = query.value("title")
            self.journal_idR.addItem(title, journal_id)

    def load_manga_data(self):
        query = QSqlQuery()
        query.prepare("SELECT * FROM Manga WHERE id = :id")
        query.bindValue(":id", self.manga_id)

        if query.exec() and query.next():
            self.titleR.setText(query.value("title"))

            author_id = query.value("author_id")
            index = self.author_idR.findData(author_id)
            if index >= 0:
                self.author_idR.setCurrentIndex(index)

            journal_id = query.value("journal_id")
            if journal_id:
                index = self.journal_idR.findData(journal_id)
                if index >= 0:
                    self.journal_idR.setCurrentIndex(index)

            self.statusR.setCurrentText(query.value("status"))
            self.genresR.setText(query.value("genres"))
            self.descriptionR.setPlainText(query.value("description"))

            release_date = QDate.fromString(query.value("release_date"), "yyyy-MM-dd")
            if release_date.isValid():
                self.release_dateR.setDate(release_date)

            self.age_ratingR.setCurrentText(query.value("age_rating"))
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось загрузить данные манги: {query.lastError().text()}")
            self.close()

    def update_manga(self):
        title = self.titleR.text()
        author_id = self.author_idR.currentData()
        journal_id = self.journal_idR.currentData()
        status = self.statusR.currentText()
        genres = self.genresR.text()
        description = self.descriptionR.toPlainText()
        release_date = self.release_dateR.date().toString("yyyy-MM-dd")
        age_rating = self.age_ratingR.currentText()

        if not title or not author_id:
            QMessageBox.warning(self, "Ошибка", "Заполните обязательные поля: Название и Автор")
            return

        query = QSqlQuery()
        query.prepare("""
            UPDATE Manga
            SET title = :title,
                author_id = :author_id,
                journal_id = :journal_id,
                status = :status,
                genres = :genres,
                description = :description,
                release_date = :release_date,
                age_rating = :age_rating
            WHERE id = :id
        """)
        query.bindValue(":title", title)
        query.bindValue(":author_id", author_id)
        query.bindValue(":journal_id", journal_id if journal_id else None)
        query.bindValue(":status", status)
        query.bindValue(":genres", genres)
        query.bindValue(":description", description)
        query.bindValue(":release_date", release_date)
        query.bindValue(":age_rating", age_rating)
        query.bindValue(":id", self.manga_id)

        if query.exec():
            QMessageBox.information(self, "Успех", "Данные манги успешно обновлены!")
            self.parent.manga_model.select()
            self.parent.upcoming_model.select()
            self.parent.finished_model.select()
            self.parent.vanshot_model.select()
            self.parent.update_manga_stats()
            self.close()
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось обновить мангу: {query.lastError().text()}")


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        if not setup_database():
            QMessageBox.critical(self, "Ошибка", "Не удалось настроить базу данных.")
            sys.exit(1)

        self.setup_ui()
        self.setup_models()
        self.setup_journals_chart()
        self.update_journals_stats()
        self.setup_manga_chart()
        self.update_manga_stats()
        self.update_authors_stats()

    def export_to_excel(self, model, default_filename, window_title="Сохранить как Excel"):
        try:

            desktop = os.path.join(os.path.join(os.environ['USERPROFILE']), 'Desktop')
            default_path = os.path.join(
                desktop,
                f"{default_filename}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
            )

            filename, _ = QFileDialog.getSaveFileName(
                self,
                window_title,
                default_path,
                "Excel Files (*.xlsx)"
            )

            if not filename:
                return

            wb = Workbook()
            ws = wb.active
            ws.title = "Data"

            headers = []
            for col in range(model.columnCount()):
                header = model.headerData(col, Qt.Horizontal)
                if header:
                    headers.append(header)
                    cell = ws.cell(row=1, column=col + 1, value=header)
                    cell.font = Font(bold=True)

            for row in range(model.rowCount()):
                for col in range(model.columnCount()):
                    index = model.index(row, col)
                    value = model.data(index)
                    ws.cell(row=row + 2, column=col + 1, value=value)

            for i, col in enumerate(ws.columns, 1):
                max_length = 0
                column = get_column_letter(i)
                for cell in col:
                    try:
                        if len(str(cell.value)) > max_length:
                            max_length = len(str(cell.value))
                    except:
                        pass
                adjusted_width = (max_length + 2)
                ws.column_dimensions[column].width = adjusted_width

            wb.save(filename)
            QMessageBox.information(
                self,
                "Экспорт завершен",
                f"Данные успешно экспортированы в:\n{filename}"
            )
        except Exception as e:
            QMessageBox.critical(
                self,
                "Ошибка экспорта",
                f"Не удалось экспортировать данные:\n{str(e)}"
            )

    def export_journals_to_excel(self):
        self.export_to_excel(
            self.journals_model,
            "journals",
            "Экспорт журналов в Excel"
        )

    def export_manga_to_excel(self):
        self.export_to_excel(
            self.manga_model,
            "manga",
            "Экспорт манги в Excel"
        )

    def export_authors_to_excel(self):
        self.export_to_excel(
            self.authors_model,
            "authors",
            "Экспорт авторов в Excel"
        )

    def export_localizations_to_excel(self):
        self.export_to_excel(
            self.localizations_model,
            "localizations",
            "Экспорт локализаций в Excel"
        )

    def update_authors_stats(self):
        query = QSqlQuery()
        query.exec("SELECT COUNT(*) as count FROM Authors")

        if query.next():
            count = query.value("count")
            self.quantity_author.setText(str(count))

    def setup_manga_chart(self):
        self.manga_chart = QChart()
        self.manga_chart.setTitle("Манга:")
        self.manga_chart.legend().setVisible(True)
        self.manga_chart.legend().setAlignment(Qt.AlignBottom)

        self.manga_chart.setBackgroundBrush(QBrush(Qt.white))
        self.manga_chart.setBackgroundVisible(True)
        self.manga_chart.setPlotAreaBackgroundVisible(True)
        self.manga_chart.setPlotAreaBackgroundBrush(QBrush(Qt.white))

        self.manga_chart_view = QChartView(self.manga_chart)
        self.manga_chart_view.setRenderHint(QPainter.Antialiasing)
        self.manga_chart_view.setBackgroundBrush(QBrush(Qt.white))

        title_font = self.manga_chart.titleFont()
        title_font.setPointSize(20)
        title_font.setBold(True)
        self.manga_chart.setTitleFont(title_font)
        self.manga_chart.setTitleBrush(QBrush("#269b8f"))

        layout = QVBoxLayout(self.diagram_manga)
        layout.addWidget(self.manga_chart_view)
        self.diagram_manga.setLayout(layout)

    def update_manga_stats(self):
        upcoming = 0
        finished = 0
        vanshot = 0

        query = QSqlQuery()
        query.exec("SELECT status, COUNT(*) as count FROM Manga GROUP BY status")

        while query.next():
            status = query.value("status")
            count = query.value("count")

            if status == "выпускается":
                upcoming = count
            elif status == "завершено":
                finished = count
            elif status == "ваншот":
                vanshot = count

        self.quantity_upcoming_series.setText(str(upcoming))
        self.quantity_finished_series.setText(str(finished))
        self.quantity_vanshot.setText(str(vanshot))

        self.update_manga_chart(upcoming, finished, vanshot)

    def update_manga_chart(self, upcoming, finished, vanshot):
        self.manga_chart.removeAllSeries()
        series = QPieSeries()

        colors = {
            "выпускается": QColor("#269b8f"),
            "завершено": QColor("#1d736a"),
            "ваншот": QColor("#31c4b6")
        }

        if upcoming > 0:
            slice = series.append("Выпускается", upcoming)
            slice.setColor(colors["выпускается"])
            slice.setBorderColor(Qt.black)
            slice.setBorderWidth(1)
            slice.setLabelColor(colors["выпускается"])
            slice.setLabelFont(QFont("Arial", 10, QFont.Bold))
            slice.setLabelVisible(True)

        if finished > 0:
            slice = series.append("Завершено", finished)
            slice.setColor(colors["завершено"])
            slice.setBorderColor(Qt.black)
            slice.setBorderWidth(1)
            slice.setLabelColor(colors["завершено"])
            slice.setLabelFont(QFont("Arial", 10, QFont.Bold))
            slice.setLabelVisible(True)

        if vanshot > 0:
            slice = series.append("Ваншот", vanshot)
            slice.setColor(colors["ваншот"])
            slice.setBorderColor(Qt.black)
            slice.setBorderWidth(1)
            slice.setLabelColor(colors["ваншот"])
            slice.setLabelFont(QFont("Arial", 10, QFont.Bold))
            slice.setLabelVisible(True)

        self.manga_chart.addSeries(series)

    def setup_journals_chart(self):

        self.chart = QChart()
        self.chart.setTitle("Журналы:")
        self.chart.legend().setVisible(True)
        self.chart.legend().setAlignment(Qt.AlignBottom)


        self.chart.setBackgroundBrush(QBrush(Qt.white))
        self.chart.setBackgroundVisible(True)

        self.chart.setPlotAreaBackgroundVisible(True)
        self.chart.setPlotAreaBackgroundBrush(QBrush(Qt.white))

        self.chart_view = QChartView(self.chart)
        self.chart_view.setRenderHint(QPainter.Antialiasing)

        self.chart_view.setBackgroundBrush(QBrush(Qt.white))

        layout = QVBoxLayout(self.diagram_journals)
        layout.addWidget(self.chart_view)
        self.diagram_journals.setLayout(layout)

        title_font = self.chart.titleFont()
        title_font.setPointSize(20)
        title_font.setBold(True)
        self.chart.setTitleFont(title_font)
        self.chart.setTitleBrush(QBrush("#de3d78"))

    def update_journals_stats(self):
        active = 0
        suspended = 0
        closed = 0

        query = QSqlQuery()
        query.exec("SELECT status, COUNT(*) as count FROM Journals GROUP BY status")

        while query.next():
            status = query.value("status")
            count = query.value("count")

            if status == "Активен":
                active = count
            elif status == "Перерыв":
                suspended = count
            elif status == "Закрыт":
                closed = count

        self.quantity_journals.setText(str(active))
        self.quantity_suspended_journals.setText(str(suspended))
        self.quantity_closed_journals.setText(str(closed))

        self.update_journals_chart(active, suspended, closed)

    def update_journals_chart(self, active, suspended, closed):
        self.chart.removeAllSeries()
        series = QPieSeries()

        colors = {
            "Активен": QColor("#de3d78"),
            "Перерыв": QColor("#991a49"),
            "Закрыт": QColor("#6e1334")
        }

        if active > 0:
            slice = series.append("Активен", active)
            slice.setColor(colors["Активен"])
            slice.setBorderColor(Qt.black)
            slice.setBorderWidth(1)
            slice.setLabelColor("#de3d78")
            slice.setLabelFont(QFont("Arial", 10, QFont.Bold))
            slice.setLabelVisible(True)


        if suspended > 0:
            slice = series.append("Перерыв", suspended)
            slice.setColor(colors["Перерыв"])
            slice.setBorderColor(Qt.black)
            slice.setBorderWidth(1)
            slice.setLabelColor("#991a49")
            slice.setLabelFont(QFont("Arial", 10, QFont.Bold))
            slice.setLabelVisible(True)


        if closed > 0:
            slice = series.append("Закрыт", closed)
            slice.setColor(colors["Закрыт"])
            slice.setBorderColor(Qt.black)
            slice.setBorderWidth(1)
            slice.setLabelColor("#6e1334")
            slice.setLabelFont(QFont("Arial", 10, QFont.Bold))
            slice.setLabelVisible(True)

        self.chart.addSeries(series)

    def setup_ui(self):
        for table_view in [self.JournalsBd, self.MangaBd, self.AuthorsBd, self.LocalizationsBd]:
            table_view.setSelectionBehavior(QAbstractItemView.SelectRows)
            table_view.setSelectionMode(QAbstractItemView.SingleSelection)
            table_view.setAlternatingRowColors(True)
            table_view.setSortingEnabled(True)

        self.RegJournals.clicked.connect(self.open_reg_journals_window)
        self.RedJournals.clicked.connect(self.open_red_journals_window)
        self.RegManga.clicked.connect(self.open_reg_manga_window)
        self.RedManga.clicked.connect(self.open_red_manga_window)
        self.RegAuthors.clicked.connect(self.open_reg_author_window)
        self.RedAuthors.clicked.connect(self.open_red_author_window)
        self.RegLocalizations.clicked.connect(self.open_reg_localizations_window)
        self.RedLocalizations.clicked.connect(self.open_red_localizations_window)
        self.DelJournals.clicked.connect(self.delete_journal)
        self.DelManga.clicked.connect(self.delete_manga)
        self.DelAuthors.clicked.connect(self.delete_author)
        self.DelLocalizations.clicked.connect(self.delete_localization)
        self.Learn_more.clicked.connect(self.open_chapters_window)

        self.search_journals.textChanged.connect(self.filter_journals)
        self.search_manga.textChanged.connect(self.filter_manga)
        self.search_authors.textChanged.connect(self.filter_authors)
        self.search_localizations.textChanged.connect(self.filter_localizations)

        self.ExelJournals.clicked.connect(self.export_journals_to_excel)
        self.ExelManga.clicked.connect(self.export_manga_to_excel)
        self.ExelAuthors.clicked.connect(self.export_authors_to_excel)
        self.ExelLocalizations.clicked.connect(self.export_localizations_to_excel)

    def filter_journals(self):
        search_text = self.search_journals.text().strip()
        if search_text:
            filter_str = f"title LIKE '%{search_text}%'"
            self.journals_model.setFilter(filter_str)
        else:
            self.journals_model.setFilter("")
        self.journals_model.select()

    def filter_manga(self):
        search_text = self.search_manga.text().strip()
        if search_text:
            filter_str = f"Manga.title LIKE '%{search_text}%'"
            self.manga_model.setFilter(filter_str)
            self.upcoming_model.setFilter(f"Manga.status = 'выпускается' AND Manga.title LIKE '%{search_text}%'")
            self.finished_model.setFilter(f"Manga.status = 'завершено' AND Manga.title LIKE '%{search_text}%'")
            self.vanshot_model.setFilter(f"Manga.status = 'ваншот' AND Manga.title LIKE '%{search_text}%'")
        else:
            self.manga_model.setFilter("")
            self.upcoming_model.setFilter("status = 'выпускается'")
            self.finished_model.setFilter("status = 'завершено'")
            self.vanshot_model.setFilter("status = 'ваншот'")

        self.manga_model.select()
        self.upcoming_model.select()
        self.finished_model.select()
        self.vanshot_model.select()

    def filter_authors(self):
        search_text = self.search_authors.text().strip()
        if search_text:
            filter_str = f"nickname LIKE '%{search_text}%'"
            self.authors_model.setFilter(filter_str)
        else:
            self.authors_model.setFilter("")
        self.authors_model.select()

    def filter_localizations(self):
        search_text = self.search_localizations.text().strip()
        if search_text:
            filter_str = f"manga_id IN (SELECT id FROM Manga WHERE title LIKE '%{search_text}%')"
            self.localizations_model.setFilter(filter_str)
        else:
            self.localizations_model.setFilter("")
        self.localizations_model.select()
    def open_chapters_window(self):
        selected_row = self.MangaBd.currentIndex().row()
        if selected_row < 0:
            QMessageBox.warning(self, "Ошибка", "Выберите мангу для просмотра глав")
            return

        manga_id = self.manga_model.record(selected_row).value("id")
        self.chapters_window = ChaptersWindow(manga_id, self)
        self.chapters_window.show()

    def open_red_localizations_window(self):
        selected_row = self.LocalizationsBd.currentIndex().row()
        if selected_row < 0:
            QMessageBox.warning(self, "Ошибка", "Выберите локализацию для редактирования")
            return

        localization_id = self.localizations_model.record(selected_row).value("id")
        self.red_localizations_window = RedLocalizationsWindow(localization_id, self)
        self.red_localizations_window.show()

    def open_reg_localizations_window(self):
        self.reg_localizations_window = RegLocalizationsWindow(self)
        self.reg_localizations_window.show()

    def open_red_author_window(self):
        selected_row = self.AuthorsBd.currentIndex().row()
        if selected_row < 0:
            QMessageBox.warning(self, "Ошибка", "Выберите автора для редактирования")
            return

        author_id = self.authors_model.record(selected_row).value("id")
        self.red_author_window = RedAuthorWindow(author_id, self)
        self.red_author_window.show()
        self.red_author_window.destroyed.connect(self.update_authors_stats)

    def open_reg_author_window(self):
        self.reg_author_window = RegAuthorWindow(self)
        self.reg_author_window.show()
        self.reg_author_window.destroyed.connect(self.update_authors_stats)

    def open_reg_journals_window(self):
        self.reg_journals_window = RegJournalsWindow(self)
        self.reg_journals_window.show()
        self.reg_journals_window.destroyed.connect(self.update_journals_stats)

    def open_red_journals_window(self):
        selected_row = self.JournalsBd.currentIndex().row()
        if selected_row < 0:
            QMessageBox.warning(self, "Ошибка", "Выберите журнал для редактирования")
            return

        journal_id = self.journals_model.record(selected_row).value("id")
        self.red_journals_window = RedJournalsWindow(journal_id, self)
        self.red_journals_window.show()
        self.red_journals_window.destroyed.connect(self.update_journals_stats)

    def open_reg_manga_window(self):
        self.reg_manga_window = RegMangaWindow(self)
        self.reg_manga_window.show()
        self.reg_manga_window.destroyed.connect(self.update_manga_stats)

    def open_red_manga_window(self):
        selected_row = self.MangaBd.currentIndex().row()
        if selected_row < 0:
            QMessageBox.warning(self, "Ошибка", "Выберите мангу для редактирования")
            return

        manga_id = self.manga_model.record(selected_row).value("id")
        self.red_manga_window = RedMangaWindow(manga_id, self)
        self.red_manga_window.show()
        self.red_manga_window.destroyed.connect(self.update_manga_stats)

    def delete_journal(self):
        selected_row = self.JournalsBd.currentIndex().row()
        if selected_row < 0:
            QMessageBox.warning(self, "Ошибка", "Выберите журнал для удаления")
            return

        journal_id = self.journals_model.record(selected_row).value("id")

        confirm = QMessageBox.question(
            self, "Подтверждение удаления",
            "Вы уверены, что хотите удалить этот журнал?",
            QMessageBox.Yes | QMessageBox.No
        )

        if confirm == QMessageBox.Yes:
            query = QSqlQuery()
            query.prepare("DELETE FROM Journals WHERE id = :id")
            query.bindValue(":id", journal_id)

            if query.exec():
                QMessageBox.information(self, "Успех", "Журнал успешно удален!")
                self.journals_model.select()
                self.update_journals_stats()
            else:
                QMessageBox.critical(self, "Ошибка", f"Не удалось удалить журнал: {query.lastError().text()}")

    def delete_manga(self):
        selected_row = self.MangaBd.currentIndex().row()
        if selected_row < 0:
            QMessageBox.warning(self, "Ошибка", "Выберите мангу для удаления")
            return

        manga_id = self.manga_model.record(selected_row).value("id")

        confirm = QMessageBox.question(
            self, "Подтверждение удаления",
            "Вы уверены, что хотите удалить эту мангу?",
            QMessageBox.Yes | QMessageBox.No
        )

        if confirm == QMessageBox.Yes:
            query = QSqlQuery()
            query.prepare("DELETE FROM Manga WHERE id = :id")
            query.bindValue(":id", manga_id)

            if query.exec():
                QMessageBox.information(self, "Успех", "Манга успешно удалена!")
                self.manga_model.select()
                self.upcoming_model.select()
                self.finished_model.select()
                self.vanshot_model.select()
                self.update_manga_stats()
            else:
                QMessageBox.critical(self, "Ошибка", f"Не удалось удалить мангу: {query.lastError().text()}")

    def delete_author(self):
        selected_row = self.AuthorsBd.currentIndex().row()
        if selected_row < 0:
            QMessageBox.warning(self, "Ошибка", "Выберите автора для удаления")
            return

        author_id = self.authors_model.record(selected_row).value("id")

        confirm = QMessageBox.question(
            self, "Подтверждение удаления",
            "Вы уверены, что хотите удалить этого автора?",
            QMessageBox.Yes | QMessageBox.No
        )

        if confirm == QMessageBox.Yes:
            query = QSqlQuery()
            query.prepare("DELETE FROM Authors WHERE id = :id")
            query.bindValue(":id", author_id)

            if query.exec():
                QMessageBox.information(self, "Успех", "Автор успешно удален!")
                self.authors_model.select()
                self.update_authors_stats()
            else:
                QMessageBox.critical(self, "Ошибка", f"Не удалось удалить автора: {query.lastError().text()}")

    def delete_localization(self):
        selected_row = self.LocalizationsBd.currentIndex().row()
        if selected_row < 0:
            QMessageBox.warning(self, "Ошибка", "Выберите локализацию для удаления")
            return

        localization_id = self.localizations_model.record(selected_row).value("id")

        confirm = QMessageBox.question(
            self, "Подтверждение удаления",
            "Вы уверены, что хотите удалить эту локализацию?",
            QMessageBox.Yes | QMessageBox.No
        )

        if confirm == QMessageBox.Yes:
            query = QSqlQuery()
            query.prepare("DELETE FROM Localizations WHERE id = :id")
            query.bindValue(":id", localization_id)

            if query.exec():
                QMessageBox.information(self, "Успех", "Локализация успешно удалена!")
                self.localizations_model.select()
            else:
                QMessageBox.critical(self, "Ошибка", f"Не удалось удалить локализацию: {query.lastError().text()}")

    def setup_models(self):
        self.journals_model = QSqlTableModel(self)
        self.journals_model.setTable("Journals")
        self.journals_model.select()


        headers_journals = ["Название", "ISSN", "Периодичность", "Статус", "Страна", "Возрастной рейтинг"]
        for col, header in enumerate(headers_journals, start=1):
            self.journals_model.setHeaderData(col, Qt.Horizontal, header)

        self.JournalsBd.setModel(self.journals_model)
        self.JournalsBd.hideColumn(0)
        self.JournalsBd.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        self.authors_model = QSqlTableModel(self)
        self.authors_model.setTable("Authors")
        self.authors_model.select()

        headers_authors = [
            "Псевдоним", "Имя", "Фамилия",
            "Отчество", "Страна", "Email", "Телефон"
        ]
        for col, header in enumerate(headers_authors, start=1):
            self.authors_model.setHeaderData(col, Qt.Horizontal, header)

        self.AuthorsBd.setModel(self.authors_model)
        self.AuthorsBd.hideColumn(0)
        self.AuthorsBd.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)


        self.manga_model = QSqlRelationalTableModel(self)
        self.manga_model.setTable("Manga")
        self.manga_model.setRelation(2, QSqlRelation("Authors", "id", "nickname"))
        self.manga_model.setRelation(3, QSqlRelation("Journals", "id", "title"))
        self.manga_model.select()

        headers_manga = ["Название", "Автор", "Журнал", "Статус", "Жанры", "Описание", "Дата релиза",
                         "Возрастной рейтинг"]
        for col, header in enumerate(headers_manga, start=1):
            self.manga_model.setHeaderData(col, Qt.Horizontal, header)

        self.MangaBd.setModel(self.manga_model)
        self.MangaBd.hideColumn(0)
        self.MangaBd.setItemDelegate(QSqlRelationalDelegate(self.MangaBd))
        self.MangaBd.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)


        self.upcoming_model = QSqlRelationalTableModel(self)
        self.upcoming_model.setTable("Manga")
        self.upcoming_model.setRelation(2, QSqlRelation("Authors", "id", "nickname"))
        self.upcoming_model.setRelation(3, QSqlRelation("Journals", "id", "title"))
        self.upcoming_model.setFilter("Manga.status = 'выпускается'")
        self.upcoming_model.select()

        headers = ["Название", "Автор", "Журнал", "Жанры", "Дата релиза", "Возрастной рейтинг"]
        for col, header in enumerate(headers, start=1):
            self.upcoming_model.setHeaderData(col, Qt.Horizontal, header)

        self.upcoming_seriesBd .setModel(self.upcoming_model)
        self.upcoming_seriesBd .hideColumn(0)
        self.upcoming_seriesBd .setItemDelegate(QSqlRelationalDelegate(self.upcoming_seriesBd ))
        self.upcoming_seriesBd .resizeColumnsToContents()
        self.upcoming_seriesBd.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)


        self.finished_model = QSqlRelationalTableModel(self)
        self.finished_model.setTable("Manga")
        self.finished_model.setRelation(2, QSqlRelation("Authors", "id", "nickname"))
        self.finished_model.setRelation(3, QSqlRelation("Journals", "id", "title"))
        self.finished_model.setFilter("Manga.status = 'завершено'")
        self.finished_model.select()

        for col, header in enumerate(headers_manga, start=1):
            self.finished_model.setHeaderData(col, Qt.Horizontal, header)

        self.finished_seriesBd.setModel(self.finished_model)
        self.finished_seriesBd.hideColumn(0)
        self.finished_seriesBd.setItemDelegate(QSqlRelationalDelegate(self.finished_seriesBd))
        self.finished_seriesBd.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        self.vanshot_model = QSqlRelationalTableModel(self)
        self.vanshot_model.setTable("Manga")
        self.vanshot_model.setRelation(2, QSqlRelation("Authors", "id", "nickname"))
        self.vanshot_model.setRelation(3, QSqlRelation("Journals", "id", "title"))
        self.vanshot_model.setFilter("Manga.status = 'ваншот'")
        self.vanshot_model.select()

        for col, header in enumerate(headers_manga, start=1):
            self.vanshot_model.setHeaderData(col, Qt.Horizontal, header)

        self.vanshotBd.setModel(self.vanshot_model)
        self.vanshotBd.hideColumn(0)
        self.vanshotBd.setItemDelegate(QSqlRelationalDelegate(self.vanshotBd))
        self.vanshotBd.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        self.localizations_model = QSqlRelationalTableModel(self)
        self.localizations_model.setTable("Localizations")
        self.localizations_model.setRelation(1, QSqlRelation("Manga", "id", "title"))
        self.localizations_model.setRelation(2, QSqlRelation("Journals", "id", "title"))
        self.localizations_model.select()

        headers_localizations = ["Манга", "Журнал", "Язык"]
        for col, header in enumerate(headers_localizations, start=1):
            self.localizations_model.setHeaderData(col, Qt.Horizontal, header)

        self.LocalizationsBd.setModel(self.localizations_model)
        self.LocalizationsBd.hideColumn(0)
        self.LocalizationsBd.setItemDelegate(QSqlRelationalDelegate(self.LocalizationsBd))
        self.LocalizationsBd.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        self.chapters_model = QSqlTableModel(self)
        self.chapters_model.setTable("Chapters")
        self.chapters_model.select()

        for table in [self.JournalsBd, self.MangaBd, self.AuthorsBd, self.LocalizationsBd]:
            table.resizeColumnsToContents()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
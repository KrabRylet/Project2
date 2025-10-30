# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ui_main.ui'
##
## Created by: Qt User Interface Compiler version 6.8.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QGridLayout, QHBoxLayout,
    QHeaderView, QLabel, QLineEdit, QMainWindow,
    QPushButton, QSizePolicy, QTabWidget, QTableView,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1750, 1000)
        MainWindow.setStyleSheet(u"font-family: Noto Sans SC;\n"
"                background-color: #fffff\n"
"            ")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.tabWidget = QTabWidget(self.centralwidget)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tabWidget.setEnabled(True)
        self.tabWidget.setStyleSheet(u"QTabWidget {\n"
"                                background-color: #e53935;\n"
"                                color:#e53935;\n"
"                                }\n"
"\n"
"                                QTabBar::tab {\n"
"                                color: #EEEEEE;\n"
"                                background-color:#e53935;\n"
"                                padding: 10px;\n"
"                                }\n"
"\n"
"                                QTabBar::tab:selected {\n"
"                                background-color: #cc1b18;\n"
"                                }\n"
"\n"
"                                QTabBar::tab:pressed {\n"
"                                background-color: #A91D3A;\n"
"                                }\n"
"                            ")
        self.Journal = QWidget()
        self.Journal.setObjectName(u"Journal")
        self.gridLayout_2 = QGridLayout(self.Journal)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label = QLabel(self.Journal)
        self.label.setObjectName(u"label")
        self.label.setStyleSheet(u"color: #de3d78;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 20pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.verticalLayout.addWidget(self.label)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.search_journals = QLineEdit(self.Journal)
        self.search_journals.setObjectName(u"search_journals")
        self.search_journals.setStyleSheet(u"background-color:#de3d78;\n"
"color: #F4EBDB;border-radius: 7px;\n"
"font-size: 15pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_2.addWidget(self.search_journals)

        self.RegJournals = QPushButton(self.Journal)
        self.RegJournals.setObjectName(u"RegJournals")
        self.RegJournals.setStyleSheet(u"\n"
"                                                                                                QPushButton{\n"
"                                                                                                color: rgb(255, 255,\n"
"                                                                                                255);\n"
"                                                                                                background-color:#de3d78;\n"
"                                                                                                border: 1px solid\n"
"                                                                                                rgba(255,255,255,40);\n"
"                                                                                                border-radius:7px;\n"
"                                                                                                width: 230;\n"
"                                                                                   "
                        "             height: 50;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:hover{\n"
"                                                                                                background-color:\n"
"                                                                                                #c4215d;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:pressed{\n"
"                                                                                                background-color:#de3d78;\n"
"                                                                                                }\n"
"                                                                                            ")

        self.verticalLayout_2.addWidget(self.RegJournals)

        self.RedJournals = QPushButton(self.Journal)
        self.RedJournals.setObjectName(u"RedJournals")
        self.RedJournals.setStyleSheet(u"\n"
"                                                                                                QPushButton{\n"
"                                                                                                color: rgb(255, 255,\n"
"                                                                                                255);\n"
"                                                                                                background-color:#de3d78;\n"
"                                                                                                border: 1px solid\n"
"                                                                                                rgba(255,255,255,40);\n"
"                                                                                                border-radius:7px;\n"
"                                                                                                width: 230;\n"
"                                                                                   "
                        "             height: 50;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:hover{\n"
"                                                                                                background-color:\n"
"                                                                                                #c4215d;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:pressed{\n"
"                                                                                                background-color:#de3d78;\n"
"                                                                                                }\n"
"                                                                                            ")

        self.verticalLayout_2.addWidget(self.RedJournals)

        self.DelJournals = QPushButton(self.Journal)
        self.DelJournals.setObjectName(u"DelJournals")
        self.DelJournals.setStyleSheet(u"\n"
"                                                                                                QPushButton{\n"
"                                                                                                color: rgb(255, 255,\n"
"                                                                                                255);\n"
"                                                                                                background-color:#de3d78;\n"
"                                                                                                border: 1px solid\n"
"                                                                                                rgba(255,255,255,40);\n"
"                                                                                                border-radius:7px;\n"
"                                                                                                width: 230;\n"
"                                                                                   "
                        "             height: 50;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:hover{\n"
"                                                                                                background-color:\n"
"                                                                                                #c4215d;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:pressed{\n"
"                                                                                                background-color:#de3d78;\n"
"                                                                                                }\n"
"                                                                                            ")

        self.verticalLayout_2.addWidget(self.DelJournals)

        self.ExelJournals = QPushButton(self.Journal)
        self.ExelJournals.setObjectName(u"ExelJournals")
        self.ExelJournals.setStyleSheet(u"\n"
"                                                                                                QPushButton{\n"
"                                                                                                color: rgb(255, 255,\n"
"                                                                                                255);\n"
"                                                                                                background-color:#de3d78;\n"
"                                                                                                border: 1px solid\n"
"                                                                                                rgba(255,255,255,40);\n"
"                                                                                                border-radius:7px;\n"
"                                                                                                width: 230;\n"
"                                                                                   "
                        "             height: 50;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:hover{\n"
"                                                                                                background-color:\n"
"                                                                                                #c4215d;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:pressed{\n"
"                                                                                                background-color:#de3d78;\n"
"                                                                                                }\n"
"                                                                                            ")

        self.verticalLayout_2.addWidget(self.ExelJournals)

        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.frame_2 = QFrame(self.Journal)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Shadow.Raised)

        self.verticalLayout_3.addWidget(self.frame_2)


        self.verticalLayout_2.addLayout(self.verticalLayout_3)

        self.verticalLayout_2.setStretch(5, 1)

        self.horizontalLayout.addLayout(self.verticalLayout_2)

        self.JournalsBd = QTableView(self.Journal)
        self.JournalsBd.setObjectName(u"JournalsBd")
        self.JournalsBd.setStyleSheet(u"")

        self.horizontalLayout.addWidget(self.JournalsBd)

        self.horizontalLayout.setStretch(0, 1)
        self.horizontalLayout.setStretch(1, 15)

        self.verticalLayout.addLayout(self.horizontalLayout)


        self.gridLayout_2.addLayout(self.verticalLayout, 0, 0, 1, 1)

        self.tabWidget.addTab(self.Journal, "")
        self.Manga = QWidget()
        self.Manga.setObjectName(u"Manga")
        self.gridLayout_3 = QGridLayout(self.Manga)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.tabWidget_2 = QTabWidget(self.Manga)
        self.tabWidget_2.setObjectName(u"tabWidget_2")
        self.tabWidget_2.setStyleSheet(u"QTabWidget {\n"
"                                background-color: #067f72;\n"
"                                color:#e53935;\n"
"                                }\n"
"\n"
"                                QTabBar::tab {\n"
"                                color: #EEEEEE;\n"
"                                background-color:#269b8f;\n"
"                                padding: 10px;\n"
"                                }\n"
"\n"
"                                QTabBar::tab:selected {\n"
"                                background-color: #067f72;\n"
"                                }\n"
"\n"
"                                QTabBar::tab:pressed {\n"
"                                background-color: #A91D3A;\n"
"                                }\n"
"                            ")
        self.all_manga = QWidget()
        self.all_manga.setObjectName(u"all_manga")
        self.gridLayout_4 = QGridLayout(self.all_manga)
        self.gridLayout_4.setObjectName(u"gridLayout_4")
        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.label_2 = QLabel(self.all_manga)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setStyleSheet(u"color: #269b8f;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 20pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.verticalLayout_4.addWidget(self.label_2)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.verticalLayout_8 = QVBoxLayout()
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.search_manga = QLineEdit(self.all_manga)
        self.search_manga.setObjectName(u"search_manga")
        self.search_manga.setStyleSheet(u"background-color:#269b8f;\n"
"color: #F4EBDB;border-radius: 7px;\n"
"font-size: 15pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_8.addWidget(self.search_manga)

        self.RegManga = QPushButton(self.all_manga)
        self.RegManga.setObjectName(u"RegManga")
        self.RegManga.setStyleSheet(u"\n"
"                                                                                                QPushButton{\n"
"                                                                                                color: rgb(255, 255,\n"
"                                                                                                255);\n"
"                                                                                                background-color:#269b8f;\n"
"                                                                                                border: 1px solid\n"
"                                                                                                rgba(255,255,255,40);\n"
"                                                                                                border-radius:7px;\n"
"                                                                                                width: 230;\n"
"                                                                                   "
                        "             height: 50;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:hover{\n"
"                                                                                                background-color:\n"
"                                                                                                #067f72;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:pressed{\n"
"                                                                                                background-color:#269b8f;\n"
"                                                                                                }\n"
"                                                                                            ")

        self.verticalLayout_8.addWidget(self.RegManga)

        self.RedManga = QPushButton(self.all_manga)
        self.RedManga.setObjectName(u"RedManga")
        self.RedManga.setStyleSheet(u"\n"
"                                                                                                QPushButton{\n"
"                                                                                                color: rgb(255, 255,\n"
"                                                                                                255);\n"
"                                                                                                background-color:#269b8f;\n"
"                                                                                                border: 1px solid\n"
"                                                                                                rgba(255,255,255,40);\n"
"                                                                                                border-radius:7px;\n"
"                                                                                                width: 230;\n"
"                                                                                   "
                        "             height: 50;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:hover{\n"
"                                                                                                background-color:\n"
"                                                                                                #067f72;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:pressed{\n"
"                                                                                                background-color:#269b8f;\n"
"                                                                                                }\n"
"                                                                                            ")

        self.verticalLayout_8.addWidget(self.RedManga)

        self.DelManga = QPushButton(self.all_manga)
        self.DelManga.setObjectName(u"DelManga")
        self.DelManga.setStyleSheet(u"\n"
"                                                                                                QPushButton{\n"
"                                                                                                color: rgb(255, 255,\n"
"                                                                                                255);\n"
"                                                                                                background-color:#269b8f;\n"
"                                                                                                border: 1px solid\n"
"                                                                                                rgba(255,255,255,40);\n"
"                                                                                                border-radius:7px;\n"
"                                                                                                width: 230;\n"
"                                                                                   "
                        "             height: 50;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:hover{\n"
"                                                                                                background-color:\n"
"                                                                                                #067f72;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:pressed{\n"
"                                                                                                background-color:#269b8f;\n"
"                                                                                                }\n"
"                                                                                            ")

        self.verticalLayout_8.addWidget(self.DelManga)

        self.Learn_more = QPushButton(self.all_manga)
        self.Learn_more.setObjectName(u"Learn_more")
        self.Learn_more.setStyleSheet(u"\n"
"                                                                                                QPushButton{\n"
"                                                                                                color: rgb(255, 255,\n"
"                                                                                                255);\n"
"                                                                                                background-color:#269b8f;\n"
"                                                                                                border: 1px solid\n"
"                                                                                                rgba(255,255,255,40);\n"
"                                                                                                border-radius:7px;\n"
"                                                                                                width: 230;\n"
"                                                                                   "
                        "             height: 50;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:hover{\n"
"                                                                                                background-color:\n"
"                                                                                                #067f72;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:pressed{\n"
"                                                                                                background-color:#269b8f;\n"
"                                                                                                }\n"
"                                                                                            ")

        self.verticalLayout_8.addWidget(self.Learn_more)

        self.ExelManga = QPushButton(self.all_manga)
        self.ExelManga.setObjectName(u"ExelManga")
        self.ExelManga.setStyleSheet(u"\n"
"                                                                                                QPushButton{\n"
"                                                                                                color: rgb(255, 255,\n"
"                                                                                                255);\n"
"                                                                                                background-color:#269b8f;\n"
"                                                                                                border: 1px solid\n"
"                                                                                                rgba(255,255,255,40);\n"
"                                                                                                border-radius:7px;\n"
"                                                                                                width: 230;\n"
"                                                                                   "
                        "             height: 50;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:hover{\n"
"                                                                                                background-color:\n"
"                                                                                                #067f72;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:pressed{\n"
"                                                                                                background-color:#269b8f;\n"
"                                                                                                }\n"
"                                                                                            ")

        self.verticalLayout_8.addWidget(self.ExelManga)

        self.gridLayout_8 = QGridLayout()
        self.gridLayout_8.setObjectName(u"gridLayout_8")
        self.frame = QFrame(self.all_manga)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)

        self.gridLayout_8.addWidget(self.frame, 0, 0, 1, 1)


        self.verticalLayout_8.addLayout(self.gridLayout_8)

        self.verticalLayout_8.setStretch(6, 1)

        self.horizontalLayout_2.addLayout(self.verticalLayout_8)

        self.MangaBd = QTableView(self.all_manga)
        self.MangaBd.setObjectName(u"MangaBd")

        self.horizontalLayout_2.addWidget(self.MangaBd)

        self.horizontalLayout_2.setStretch(0, 1)
        self.horizontalLayout_2.setStretch(1, 15)

        self.verticalLayout_4.addLayout(self.horizontalLayout_2)

        self.verticalLayout_4.setStretch(0, 1)
        self.verticalLayout_4.setStretch(1, 15)

        self.gridLayout_4.addLayout(self.verticalLayout_4, 0, 0, 1, 1)

        self.tabWidget_2.addTab(self.all_manga, "")
        self.upcoming_series = QWidget()
        self.upcoming_series.setObjectName(u"upcoming_series")
        self.gridLayout_5 = QGridLayout(self.upcoming_series)
        self.gridLayout_5.setObjectName(u"gridLayout_5")
        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.label_3 = QLabel(self.upcoming_series)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setStyleSheet(u"color: #269b8f;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 20pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.verticalLayout_5.addWidget(self.label_3)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.upcoming_seriesBd = QTableView(self.upcoming_series)
        self.upcoming_seriesBd.setObjectName(u"upcoming_seriesBd")

        self.horizontalLayout_5.addWidget(self.upcoming_seriesBd)

        self.horizontalLayout_5.setStretch(0, 15)

        self.verticalLayout_5.addLayout(self.horizontalLayout_5)

        self.verticalLayout_5.setStretch(0, 1)
        self.verticalLayout_5.setStretch(1, 15)

        self.gridLayout_5.addLayout(self.verticalLayout_5, 0, 0, 1, 1)

        self.tabWidget_2.addTab(self.upcoming_series, "")
        self.finished_series = QWidget()
        self.finished_series.setObjectName(u"finished_series")
        self.gridLayout_6 = QGridLayout(self.finished_series)
        self.gridLayout_6.setObjectName(u"gridLayout_6")
        self.verticalLayout_6 = QVBoxLayout()
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.label_4 = QLabel(self.finished_series)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setStyleSheet(u"color: #269b8f;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 20pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.verticalLayout_6.addWidget(self.label_4)

        self.horizontalLayout_8 = QHBoxLayout()
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.finished_seriesBd = QTableView(self.finished_series)
        self.finished_seriesBd.setObjectName(u"finished_seriesBd")

        self.horizontalLayout_8.addWidget(self.finished_seriesBd)

        self.horizontalLayout_8.setStretch(0, 15)

        self.verticalLayout_6.addLayout(self.horizontalLayout_8)

        self.verticalLayout_6.setStretch(0, 1)
        self.verticalLayout_6.setStretch(1, 15)

        self.gridLayout_6.addLayout(self.verticalLayout_6, 0, 0, 1, 1)

        self.tabWidget_2.addTab(self.finished_series, "")
        self.vanshot = QWidget()
        self.vanshot.setObjectName(u"vanshot")
        self.gridLayout_7 = QGridLayout(self.vanshot)
        self.gridLayout_7.setObjectName(u"gridLayout_7")
        self.verticalLayout_7 = QVBoxLayout()
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.label_5 = QLabel(self.vanshot)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setStyleSheet(u"color: #269b8f;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 20pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.verticalLayout_7.addWidget(self.label_5)

        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.vanshotBd = QTableView(self.vanshot)
        self.vanshotBd.setObjectName(u"vanshotBd")

        self.horizontalLayout_9.addWidget(self.vanshotBd)

        self.horizontalLayout_9.setStretch(0, 15)

        self.verticalLayout_7.addLayout(self.horizontalLayout_9)

        self.verticalLayout_7.setStretch(0, 1)
        self.verticalLayout_7.setStretch(1, 15)

        self.gridLayout_7.addLayout(self.verticalLayout_7, 0, 0, 1, 1)

        self.tabWidget_2.addTab(self.vanshot, "")

        self.gridLayout_3.addWidget(self.tabWidget_2, 0, 0, 1, 1)

        self.tabWidget.addTab(self.Manga, "")
        self.Authors = QWidget()
        self.Authors.setObjectName(u"Authors")
        self.gridLayout_9 = QGridLayout(self.Authors)
        self.gridLayout_9.setObjectName(u"gridLayout_9")
        self.verticalLayout_10 = QVBoxLayout()
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.label_6 = QLabel(self.Authors)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setStyleSheet(u"color: #a3a82c;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 20pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.verticalLayout_10.addWidget(self.label_6)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.verticalLayout_11 = QVBoxLayout()
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.search_authors = QLineEdit(self.Authors)
        self.search_authors.setObjectName(u"search_authors")
        self.search_authors.setStyleSheet(u"background-color:#a3a82c;\n"
"color: #F4EBDB;border-radius: 7px;\n"
"font-size: 15pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_11.addWidget(self.search_authors)

        self.RegAuthors = QPushButton(self.Authors)
        self.RegAuthors.setObjectName(u"RegAuthors")
        self.RegAuthors.setStyleSheet(u"\n"
"                                                                                                QPushButton{\n"
"                                                                                                color: rgb(255, 255,\n"
"                                                                                                255);\n"
"                                                                                                background-color:#a3a82c;\n"
"                                                                                                border: 1px solid\n"
"                                                                                                rgba(255,255,255,40);\n"
"                                                                                                border-radius:7px;\n"
"                                                                                                width: 230;\n"
"                                                                                   "
                        "             height: 50;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:hover{\n"
"                                                                                                background-color:\n"
"                                                                                                #7f8222;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:pressed{\n"
"                                                                                                background-color:#a3a82c;\n"
"                                                                                                }\n"
"                                                                                            ")

        self.verticalLayout_11.addWidget(self.RegAuthors)

        self.RedAuthors = QPushButton(self.Authors)
        self.RedAuthors.setObjectName(u"RedAuthors")
        self.RedAuthors.setStyleSheet(u"\n"
"                                                                                                QPushButton{\n"
"                                                                                                color: rgb(255, 255,\n"
"                                                                                                255);\n"
"                                                                                                background-color:#a3a82c;\n"
"                                                                                                border: 1px solid\n"
"                                                                                                rgba(255,255,255,40);\n"
"                                                                                                border-radius:7px;\n"
"                                                                                                width: 230;\n"
"                                                                                   "
                        "             height: 50;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:hover{\n"
"                                                                                                background-color:\n"
"                                                                                                #7f8222;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:pressed{\n"
"                                                                                                background-color:#a3a82c;\n"
"                                                                                                }\n"
"                                                                                            ")

        self.verticalLayout_11.addWidget(self.RedAuthors)

        self.DelAuthors = QPushButton(self.Authors)
        self.DelAuthors.setObjectName(u"DelAuthors")
        self.DelAuthors.setStyleSheet(u"\n"
"                                                                                                QPushButton{\n"
"                                                                                                color: rgb(255, 255,\n"
"                                                                                                255);\n"
"                                                                                                background-color:#a3a82c;\n"
"                                                                                                border: 1px solid\n"
"                                                                                                rgba(255,255,255,40);\n"
"                                                                                                border-radius:7px;\n"
"                                                                                                width: 230;\n"
"                                                                                   "
                        "             height: 50;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:hover{\n"
"                                                                                                background-color:\n"
"                                                                                                #7f8222;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:pressed{\n"
"                                                                                                background-color:#a3a82c;\n"
"                                                                                                }\n"
"                                                                                            ")

        self.verticalLayout_11.addWidget(self.DelAuthors)

        self.ExelAuthors = QPushButton(self.Authors)
        self.ExelAuthors.setObjectName(u"ExelAuthors")
        self.ExelAuthors.setStyleSheet(u"\n"
"                                                                                                QPushButton{\n"
"                                                                                                color: rgb(255, 255,\n"
"                                                                                                255);\n"
"                                                                                                background-color:#a3a82c;\n"
"                                                                                                border: 1px solid\n"
"                                                                                                rgba(255,255,255,40);\n"
"                                                                                                border-radius:7px;\n"
"                                                                                                width: 230;\n"
"                                                                                   "
                        "             height: 50;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:hover{\n"
"                                                                                                background-color:\n"
"                                                                                                #7f8222;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:pressed{\n"
"                                                                                                background-color:#a3a82c;\n"
"                                                                                                }\n"
"                                                                                            ")

        self.verticalLayout_11.addWidget(self.ExelAuthors)

        self.verticalLayout_12 = QVBoxLayout()
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.frame_6 = QFrame(self.Authors)
        self.frame_6.setObjectName(u"frame_6")
        self.frame_6.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_6.setFrameShadow(QFrame.Shadow.Raised)

        self.verticalLayout_12.addWidget(self.frame_6)


        self.verticalLayout_11.addLayout(self.verticalLayout_12)

        self.verticalLayout_11.setStretch(5, 1)

        self.horizontalLayout_3.addLayout(self.verticalLayout_11)

        self.AuthorsBd = QTableView(self.Authors)
        self.AuthorsBd.setObjectName(u"AuthorsBd")

        self.horizontalLayout_3.addWidget(self.AuthorsBd)

        self.horizontalLayout_3.setStretch(0, 1)
        self.horizontalLayout_3.setStretch(1, 15)

        self.verticalLayout_10.addLayout(self.horizontalLayout_3)

        self.verticalLayout_10.setStretch(0, 1)
        self.verticalLayout_10.setStretch(1, 15)

        self.gridLayout_9.addLayout(self.verticalLayout_10, 0, 0, 1, 1)

        self.tabWidget.addTab(self.Authors, "")
        self.Localizations = QWidget()
        self.Localizations.setObjectName(u"Localizations")
        self.gridLayout_10 = QGridLayout(self.Localizations)
        self.gridLayout_10.setObjectName(u"gridLayout_10")
        self.verticalLayout_13 = QVBoxLayout()
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.label_7 = QLabel(self.Localizations)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setStyleSheet(u"color: #f69026;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 20pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.verticalLayout_13.addWidget(self.label_7)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.verticalLayout_14 = QVBoxLayout()
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.search_localizations = QLineEdit(self.Localizations)
        self.search_localizations.setObjectName(u"search_localizations")
        self.search_localizations.setStyleSheet(u"background-color:#f69026;\n"
"color: #F4EBDB;border-radius: 7px;\n"
"font-size: 15pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_14.addWidget(self.search_localizations)

        self.RegLocalizations = QPushButton(self.Localizations)
        self.RegLocalizations.setObjectName(u"RegLocalizations")
        self.RegLocalizations.setStyleSheet(u"\n"
"                                                                                                QPushButton{\n"
"                                                                                                color: rgb(255, 255,\n"
"                                                                                                255);\n"
"                                                                                                background-color:#f69026;\n"
"                                                                                                border: 1px solid\n"
"                                                                                                rgba(255,255,255,40);\n"
"                                                                                                border-radius:7px;\n"
"                                                                                                width: 230;\n"
"                                                                                   "
                        "             height: 50;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:hover{\n"
"                                                                                                background-color:\n"
"                                                                                                #e97806;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:pressed{\n"
"                                                                                                background-color:#f69026;;\n"
"                                                                                                }\n"
"                                                                                            ")

        self.verticalLayout_14.addWidget(self.RegLocalizations)

        self.RedLocalizations = QPushButton(self.Localizations)
        self.RedLocalizations.setObjectName(u"RedLocalizations")
        self.RedLocalizations.setStyleSheet(u"\n"
"                                                                                                QPushButton{\n"
"                                                                                                color: rgb(255, 255,\n"
"                                                                                                255);\n"
"                                                                                                background-color:#f69026;;\n"
"                                                                                                border: 1px solid\n"
"                                                                                                rgba(255,255,255,40);\n"
"                                                                                                border-radius:7px;\n"
"                                                                                                width: 230;\n"
"                                                                                  "
                        "              height: 50;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:hover{\n"
"                                                                                                background-color:\n"
"                                                                                                #e97806;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:pressed{\n"
"                                                                                                background-color:#f69026;;\n"
"                                                                                                }\n"
"                                                                                            ")

        self.verticalLayout_14.addWidget(self.RedLocalizations)

        self.DelLocalizations = QPushButton(self.Localizations)
        self.DelLocalizations.setObjectName(u"DelLocalizations")
        self.DelLocalizations.setStyleSheet(u"\n"
"                                                                                                QPushButton{\n"
"                                                                                                color: rgb(255, 255,\n"
"                                                                                                255);\n"
"                                                                                                background-color:#f69026;;\n"
"                                                                                                border: 1px solid\n"
"                                                                                                rgba(255,255,255,40);\n"
"                                                                                                border-radius:7px;\n"
"                                                                                                width: 230;\n"
"                                                                                  "
                        "              height: 50;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:hover{\n"
"                                                                                                background-color:\n"
"                                                                                                #e97806;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:pressed{\n"
"                                                                                                background-color:#f69026;;\n"
"                                                                                                }\n"
"                                                                                            ")

        self.verticalLayout_14.addWidget(self.DelLocalizations)

        self.ExelLocalizations = QPushButton(self.Localizations)
        self.ExelLocalizations.setObjectName(u"ExelLocalizations")
        self.ExelLocalizations.setStyleSheet(u"\n"
"                                                                                                QPushButton{\n"
"                                                                                                color: rgb(255, 255,\n"
"                                                                                                255);\n"
"                                                                                                background-color:#f69026;;\n"
"                                                                                                border: 1px solid\n"
"                                                                                                rgba(255,255,255,40);\n"
"                                                                                                border-radius:7px;\n"
"                                                                                                width: 230;\n"
"                                                                                  "
                        "              height: 50;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:hover{\n"
"                                                                                                background-color:\n"
"                                                                                                #e97806;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:pressed{\n"
"                                                                                                background-color:#f69026;;\n"
"                                                                                                }\n"
"                                                                                            ")

        self.verticalLayout_14.addWidget(self.ExelLocalizations)

        self.verticalLayout_15 = QVBoxLayout()
        self.verticalLayout_15.setObjectName(u"verticalLayout_15")
        self.frame_7 = QFrame(self.Localizations)
        self.frame_7.setObjectName(u"frame_7")
        self.frame_7.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_7.setFrameShadow(QFrame.Shadow.Raised)

        self.verticalLayout_15.addWidget(self.frame_7)


        self.verticalLayout_14.addLayout(self.verticalLayout_15)

        self.verticalLayout_14.setStretch(5, 1)

        self.horizontalLayout_4.addLayout(self.verticalLayout_14)

        self.LocalizationsBd = QTableView(self.Localizations)
        self.LocalizationsBd.setObjectName(u"LocalizationsBd")

        self.horizontalLayout_4.addWidget(self.LocalizationsBd)

        self.horizontalLayout_4.setStretch(0, 1)
        self.horizontalLayout_4.setStretch(1, 15)

        self.verticalLayout_13.addLayout(self.horizontalLayout_4)

        self.verticalLayout_13.setStretch(0, 1)
        self.verticalLayout_13.setStretch(1, 15)

        self.gridLayout_10.addLayout(self.verticalLayout_13, 0, 0, 1, 1)

        self.tabWidget.addTab(self.Localizations, "")
        self.Analytics = QWidget()
        self.Analytics.setObjectName(u"Analytics")
        self.gridLayout_12 = QGridLayout(self.Analytics)
        self.gridLayout_12.setObjectName(u"gridLayout_12")
        self.verticalLayout_24 = QVBoxLayout()
        self.verticalLayout_24.setObjectName(u"verticalLayout_24")
        self.verticalLayout_9 = QVBoxLayout()
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.verticalLayout_18 = QVBoxLayout()
        self.verticalLayout_18.setObjectName(u"verticalLayout_18")
        self.horizontalLayout_15 = QHBoxLayout()
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.label_9 = QLabel(self.Analytics)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setStyleSheet(u"color: #de3d78;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 20pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.horizontalLayout_15.addWidget(self.label_9)

        self.quantity_journals = QLabel(self.Analytics)
        self.quantity_journals.setObjectName(u"quantity_journals")
        self.quantity_journals.setAutoFillBackground(False)
        self.quantity_journals.setStyleSheet(u"color: #de3d78;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 25pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.horizontalLayout_15.addWidget(self.quantity_journals)

        self.horizontalLayout_15.setStretch(1, 1)

        self.verticalLayout_18.addLayout(self.horizontalLayout_15)

        self.horizontalLayout_13 = QHBoxLayout()
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.label_13 = QLabel(self.Analytics)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setStyleSheet(u"color: #E96193;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 15pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.horizontalLayout_13.addWidget(self.label_13)

        self.quantity_suspended_journals = QLabel(self.Analytics)
        self.quantity_suspended_journals.setObjectName(u"quantity_suspended_journals")
        self.quantity_suspended_journals.setStyleSheet(u"color: #E96193;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 15pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.horizontalLayout_13.addWidget(self.quantity_suspended_journals)

        self.horizontalLayout_13.setStretch(1, 1)

        self.verticalLayout_18.addLayout(self.horizontalLayout_13)

        self.horizontalLayout_14 = QHBoxLayout()
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.label_11 = QLabel(self.Analytics)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setStyleSheet(u"color: #F978A7;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 15pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.horizontalLayout_14.addWidget(self.label_11)

        self.quantity_closed_journals = QLabel(self.Analytics)
        self.quantity_closed_journals.setObjectName(u"quantity_closed_journals")
        self.quantity_closed_journals.setStyleSheet(u"color: #F978A7;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 15pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.horizontalLayout_14.addWidget(self.quantity_closed_journals)

        self.horizontalLayout_14.setStretch(1, 1)

        self.verticalLayout_18.addLayout(self.horizontalLayout_14)

        self.verticalLayout_18.setStretch(0, 2)
        self.verticalLayout_18.setStretch(1, 1)
        self.verticalLayout_18.setStretch(2, 1)

        self.horizontalLayout_7.addLayout(self.verticalLayout_18)

        self.verticalLayout_17 = QVBoxLayout()
        self.verticalLayout_17.setObjectName(u"verticalLayout_17")
        self.horizontalLayout_12 = QHBoxLayout()
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.label_15 = QLabel(self.Analytics)
        self.label_15.setObjectName(u"label_15")
        self.label_15.setStyleSheet(u"color: #269b8f;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 20pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.horizontalLayout_12.addWidget(self.label_15)

        self.quantity_upcoming_series = QLabel(self.Analytics)
        self.quantity_upcoming_series.setObjectName(u"quantity_upcoming_series")
        self.quantity_upcoming_series.setStyleSheet(u"color: #269b8f;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 25pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.horizontalLayout_12.addWidget(self.quantity_upcoming_series)

        self.horizontalLayout_12.setStretch(1, 1)

        self.verticalLayout_17.addLayout(self.horizontalLayout_12)

        self.horizontalLayout_11 = QHBoxLayout()
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.label_17 = QLabel(self.Analytics)
        self.label_17.setObjectName(u"label_17")
        self.label_17.setStyleSheet(u"color: #52B3A9;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 15pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.horizontalLayout_11.addWidget(self.label_17)

        self.quantity_finished_series = QLabel(self.Analytics)
        self.quantity_finished_series.setObjectName(u"quantity_finished_series")
        self.quantity_finished_series.setStyleSheet(u"color: #52B3A9;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 15pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.horizontalLayout_11.addWidget(self.quantity_finished_series)

        self.horizontalLayout_11.setStretch(1, 1)

        self.verticalLayout_17.addLayout(self.horizontalLayout_11)

        self.horizontalLayout_10 = QHBoxLayout()
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.label_19 = QLabel(self.Analytics)
        self.label_19.setObjectName(u"label_19")
        self.label_19.setStyleSheet(u"color: #68BFB6;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 15pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.horizontalLayout_10.addWidget(self.label_19)

        self.quantity_vanshot = QLabel(self.Analytics)
        self.quantity_vanshot.setObjectName(u"quantity_vanshot")
        self.quantity_vanshot.setStyleSheet(u"color: #68BFB6;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 15pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.horizontalLayout_10.addWidget(self.quantity_vanshot)

        self.horizontalLayout_10.setStretch(1, 1)

        self.verticalLayout_17.addLayout(self.horizontalLayout_10)

        self.verticalLayout_17.setStretch(0, 2)
        self.verticalLayout_17.setStretch(1, 1)
        self.verticalLayout_17.setStretch(2, 1)

        self.horizontalLayout_7.addLayout(self.verticalLayout_17)

        self.verticalLayout_16 = QVBoxLayout()
        self.verticalLayout_16.setObjectName(u"verticalLayout_16")
        self.horizontalLayout_18 = QHBoxLayout()
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.label_20 = QLabel(self.Analytics)
        self.label_20.setObjectName(u"label_20")
        self.label_20.setStyleSheet(u"color: #a3a82c;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 20pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.horizontalLayout_18.addWidget(self.label_20)

        self.quantity_author = QLabel(self.Analytics)
        self.quantity_author.setObjectName(u"quantity_author")
        self.quantity_author.setStyleSheet(u"color: #a3a82c;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 25pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.horizontalLayout_18.addWidget(self.quantity_author)

        self.horizontalLayout_18.setStretch(1, 1)

        self.verticalLayout_16.addLayout(self.horizontalLayout_18)

        self.horizontalLayout_16 = QHBoxLayout()
        self.horizontalLayout_16.setObjectName(u"horizontalLayout_16")

        self.verticalLayout_16.addLayout(self.horizontalLayout_16)

        self.horizontalLayout_17 = QHBoxLayout()
        self.horizontalLayout_17.setObjectName(u"horizontalLayout_17")

        self.verticalLayout_16.addLayout(self.horizontalLayout_17)

        self.verticalLayout_16.setStretch(0, 2)
        self.verticalLayout_16.setStretch(1, 1)
        self.verticalLayout_16.setStretch(2, 1)

        self.horizontalLayout_7.addLayout(self.verticalLayout_16)

        self.horizontalLayout_7.setStretch(0, 1)
        self.horizontalLayout_7.setStretch(1, 1)
        self.horizontalLayout_7.setStretch(2, 1)

        self.verticalLayout_9.addLayout(self.horizontalLayout_7)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.verticalLayout_23 = QVBoxLayout()
        self.verticalLayout_23.setObjectName(u"verticalLayout_23")
        self.frame_5 = QFrame(self.Analytics)
        self.frame_5.setObjectName(u"frame_5")
        self.frame_5.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_5.setFrameShadow(QFrame.Shadow.Raised)

        self.verticalLayout_23.addWidget(self.frame_5)


        self.horizontalLayout_6.addLayout(self.verticalLayout_23)

        self.verticalLayout_22 = QVBoxLayout()
        self.verticalLayout_22.setObjectName(u"verticalLayout_22")
        self.diagram_journals = QWidget(self.Analytics)
        self.diagram_journals.setObjectName(u"diagram_journals")

        self.verticalLayout_22.addWidget(self.diagram_journals)


        self.horizontalLayout_6.addLayout(self.verticalLayout_22)

        self.verticalLayout_21 = QVBoxLayout()
        self.verticalLayout_21.setObjectName(u"verticalLayout_21")
        self.frame_4 = QFrame(self.Analytics)
        self.frame_4.setObjectName(u"frame_4")
        self.frame_4.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_4.setFrameShadow(QFrame.Shadow.Raised)

        self.verticalLayout_21.addWidget(self.frame_4)


        self.horizontalLayout_6.addLayout(self.verticalLayout_21)

        self.verticalLayout_20 = QVBoxLayout()
        self.verticalLayout_20.setObjectName(u"verticalLayout_20")
        self.diagram_manga = QWidget(self.Analytics)
        self.diagram_manga.setObjectName(u"diagram_manga")

        self.verticalLayout_20.addWidget(self.diagram_manga)


        self.horizontalLayout_6.addLayout(self.verticalLayout_20)

        self.verticalLayout_19 = QVBoxLayout()
        self.verticalLayout_19.setObjectName(u"verticalLayout_19")
        self.frame_3 = QFrame(self.Analytics)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_3.setFrameShadow(QFrame.Shadow.Raised)

        self.verticalLayout_19.addWidget(self.frame_3)


        self.horizontalLayout_6.addLayout(self.verticalLayout_19)

        self.horizontalLayout_6.setStretch(0, 1)
        self.horizontalLayout_6.setStretch(1, 3)
        self.horizontalLayout_6.setStretch(2, 1)
        self.horizontalLayout_6.setStretch(3, 3)
        self.horizontalLayout_6.setStretch(4, 1)

        self.verticalLayout_9.addLayout(self.horizontalLayout_6)

        self.verticalLayout_9.setStretch(0, 1)
        self.verticalLayout_9.setStretch(1, 5)

        self.verticalLayout_24.addLayout(self.verticalLayout_9)

        self.verticalLayout_24.setStretch(0, 20)

        self.gridLayout_12.addLayout(self.verticalLayout_24, 0, 0, 1, 1)

        self.tabWidget.addTab(self.Analytics, "")

        self.gridLayout.addWidget(self.tabWidget, 0, 0, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        self.tabWidget.setCurrentIndex(0)
        self.tabWidget_2.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043f\u0438\u0441\u043e\u043a \u0416\u0443\u0440\u043d\u0430\u043b\u043e\u0432", None))
        self.search_journals.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u0412\u0432\u0435\u0434\u0438\u0442\u0435 \u043d\u0430\u0437\u0432\u0430\u043d\u0438\u0435", None))
        self.RegJournals.setText(QCoreApplication.translate("MainWindow", u"\u0414\u043e\u0431\u0430\u0432\u043b\u0435\u043d\u0438\u0435", None))
        self.RedJournals.setText(QCoreApplication.translate("MainWindow", u"\u0420\u0435\u0434\u0430\u043a\u0442\u0438\u0440\u043e\u0432\u0430\u043d\u0438\u0435", None))
        self.DelJournals.setText(QCoreApplication.translate("MainWindow", u"\u0423\u0434\u0430\u043b\u0435\u043d\u0438\u0435", None))
        self.ExelJournals.setText(QCoreApplication.translate("MainWindow", u"\u0412\u044b\u0432\u0435\u0441\u0442\u0438 \u0432 Ecxel", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.Journal), QCoreApplication.translate("MainWindow", u"\u0416\u0443\u0440\u043d\u0430\u043b\u044b", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>         \u0421\u043f\u0438\u0441\u043e\u043a \u0432\u0441\u0435\u0439 \u043c\u0430\u043d\u0433\u0438</p></body></html>", None))
        self.search_manga.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u0412\u0432\u0435\u0434\u0438\u0442\u0435 \u043d\u0430\u0437\u0432\u0430\u043d\u0438\u0435", None))
        self.RegManga.setText(QCoreApplication.translate("MainWindow", u"\u0414\u043e\u0431\u0430\u0432\u043b\u0435\u043d\u0438\u0435", None))
        self.RedManga.setText(QCoreApplication.translate("MainWindow", u"\u0420\u0435\u0434\u0430\u043a\u0442\u0438\u0440\u043e\u0432\u0430\u043d\u0438\u0435", None))
        self.DelManga.setText(QCoreApplication.translate("MainWindow", u"\u0423\u0434\u0430\u043b\u0435\u043d\u0438\u0435", None))
        self.Learn_more.setText(QCoreApplication.translate("MainWindow", u"\u0423\u0437\u043d\u0430\u0442\u044c \u0431\u043e\u043b\u044c\u0448\u0435", None))
        self.ExelManga.setText(QCoreApplication.translate("MainWindow", u"\u0412\u044b\u0432\u0435\u0441\u0442\u0438 \u0432 Ecxel", None))
        self.tabWidget_2.setTabText(self.tabWidget_2.indexOf(self.all_manga), QCoreApplication.translate("MainWindow", u"\u0421\u043f\u0438\u0441\u043e\u043a \u0432\u0441\u0435\u0445 \u0440\u0430\u0431\u043e\u0442", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043f\u0438\u0441\u043e\u043a \u0432\u044b\u0445\u043e\u0434\u044f\u0449\u0438\u0445 \u0441\u0435\u0440\u0438\u0439", None))
        self.tabWidget_2.setTabText(self.tabWidget_2.indexOf(self.upcoming_series), QCoreApplication.translate("MainWindow", u"\u0421\u043f\u0438\u0441\u043e\u043a \u0432\u044b\u0445\u043e\u0434\u044f\u0449\u0438\u0445 \u0441\u0435\u0440\u0438\u0439", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043f\u0438\u0441\u043e\u043a \u0437\u0430\u043a\u043e\u043d\u0447\u0435\u043d\u043d\u044b\u0445 \u0441\u0435\u0440\u0438\u0439", None))
        self.tabWidget_2.setTabText(self.tabWidget_2.indexOf(self.finished_series), QCoreApplication.translate("MainWindow", u"\u0421\u043f\u0438\u0441\u043e\u043a \u0437\u0430\u043a\u043e\u043d\u0447\u0435\u043d\u043d\u044b\u0445 \u0441\u0435\u0440\u0438\u0439", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"\u0412\u0430\u043d\u0448\u043e\u0442\u044b", None))
        self.tabWidget_2.setTabText(self.tabWidget_2.indexOf(self.vanshot), QCoreApplication.translate("MainWindow", u"\u0412\u0430\u043d\u0448\u043e\u0442\u044b", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.Manga), QCoreApplication.translate("MainWindow", u"\u041c\u0430\u043d\u0433\u0430", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"\u0410\u0432\u0442\u043e\u0440\u044b", None))
        self.search_authors.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u0412\u0432\u0435\u0434\u0438\u0442\u0435 \u043d\u0430\u0437\u0432\u0430\u043d\u0438\u0435", None))
        self.RegAuthors.setText(QCoreApplication.translate("MainWindow", u"\u0414\u043e\u0431\u0430\u0432\u043b\u0435\u043d\u0438\u0435", None))
        self.RedAuthors.setText(QCoreApplication.translate("MainWindow", u"\u0420\u0435\u0434\u0430\u043a\u0442\u0438\u0440\u043e\u0432\u0430\u043d\u0438\u0435", None))
        self.DelAuthors.setText(QCoreApplication.translate("MainWindow", u"\u0423\u0434\u0430\u043b\u0435\u043d\u0438\u0435", None))
        self.ExelAuthors.setText(QCoreApplication.translate("MainWindow", u"\u0412\u044b\u0432\u0435\u0441\u0442\u0438 \u0432 Ecxel", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.Authors), QCoreApplication.translate("MainWindow", u"\u0410\u0432\u0442\u043e\u0440\u044b", None))
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"\u041b\u043e\u043a\u0430\u043b\u0438\u0437\u0430\u0446\u0438\u0438", None))
        self.search_localizations.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u0412\u0432\u0435\u0434\u0438\u0442\u0435 \u043d\u0430\u0437\u0432\u0430\u043d\u0438\u0435", None))
        self.RegLocalizations.setText(QCoreApplication.translate("MainWindow", u"\u0414\u043e\u0431\u0430\u0432\u043b\u0435\u043d\u0438\u0435", None))
        self.RedLocalizations.setText(QCoreApplication.translate("MainWindow", u"\u0420\u0435\u0434\u0430\u043a\u0442\u0438\u0440\u043e\u0432\u0430\u043d\u0438\u0435", None))
        self.DelLocalizations.setText(QCoreApplication.translate("MainWindow", u"\u0423\u0434\u0430\u043b\u0435\u043d\u0438\u0435", None))
        self.ExelLocalizations.setText(QCoreApplication.translate("MainWindow", u"\u0412\u044b\u0432\u0435\u0441\u0442\u0438 \u0432 Ecxel", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.Localizations), QCoreApplication.translate("MainWindow", u"\u041b\u043e\u043a\u0430\u043b\u0438\u0437\u0430\u0446\u0438\u0438", None))
        self.label_9.setText(QCoreApplication.translate("MainWindow", u"\u041a\u043e\u043b-\u0432\u043e \u0432\u044b\u0445\u043e\u0434\u044f\u0449\u0438\u0445 \u0436\u0443\u0440\u043d\u0430\u043b\u043e\u0432:", None))
        self.quantity_journals.setText(QCoreApplication.translate("MainWindow", u"-", None))
        self.label_13.setText(QCoreApplication.translate("MainWindow", u"\u041a\u043e\u043b-\u0432\u043e \u043f\u0440\u0438\u043e\u0441\u0442\u0430\u043d\u043e\u0432\u043b\u0435\u043d\u043d\u044b\u0445 \u0436\u0443\u0440\u043d\u0430\u043b\u043e\u0432:", None))
        self.quantity_suspended_journals.setText(QCoreApplication.translate("MainWindow", u"-", None))
        self.label_11.setText(QCoreApplication.translate("MainWindow", u"\u041a\u043e\u043b-\u0432\u043e \u0437\u0430\u043a\u0440\u044b\u0442\u044b\u0445 \u0436\u0443\u0440\u043d\u0430\u043b\u043e\u0432:", None))
        self.quantity_closed_journals.setText(QCoreApplication.translate("MainWindow", u"-", None))
        self.label_15.setText(QCoreApplication.translate("MainWindow", u"\u041a\u043e\u043b-\u0432\u043e \u0432\u044b\u0445\u043e\u0434\u044f\u0449\u0438\u0445 \u0441\u0435\u0440\u0438\u0439:", None))
        self.quantity_upcoming_series.setText(QCoreApplication.translate("MainWindow", u"-", None))
        self.label_17.setText(QCoreApplication.translate("MainWindow", u"\u041a\u043e\u043b-\u0432\u043e \u0437\u0430\u043a\u043e\u043d\u0447\u0435\u043d\u043d\u044b\u0445 \u0441\u0435\u0440\u0438\u0439:", None))
        self.quantity_finished_series.setText(QCoreApplication.translate("MainWindow", u"-", None))
        self.label_19.setText(QCoreApplication.translate("MainWindow", u"\u041a\u043e\u043b-\u0432\u043e \u0432\u0430\u043d\u0448\u043e\u0442\u043e\u0432:", None))
        self.quantity_vanshot.setText(QCoreApplication.translate("MainWindow", u"-", None))
        self.label_20.setText(QCoreApplication.translate("MainWindow", u"\u041a\u043e\u043b-\u0432\u043e \u0430\u0432\u0442\u043e\u0440\u043e\u0432:", None))
        self.quantity_author.setText(QCoreApplication.translate("MainWindow", u"-", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.Analytics), QCoreApplication.translate("MainWindow", u"\u0410\u043d\u0430\u043b\u0438\u0442\u0438\u043a\u0430", None))
    # retranslateUi


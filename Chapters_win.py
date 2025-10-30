# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Chapters_win.ui'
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
    QTextBrowser, QVBoxLayout, QWidget)

class Ui_ChaptersWindow(object):
    def setupUi(self, ChaptersWindow):
        if not ChaptersWindow.objectName():
            ChaptersWindow.setObjectName(u"ChaptersWindow")
        ChaptersWindow.resize(1200, 700)
        ChaptersWindow.setStyleSheet(u"font-family: Noto Sans SC;\n"
"                background-color: #fffff\n"
"            ")
        self.centralwidget = QWidget(ChaptersWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout_2 = QGridLayout(self.centralwidget)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.label_2 = QLabel(self.centralwidget)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setStyleSheet(u"color: #a245b3;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 20pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.horizontalLayout_2.addWidget(self.label_2)

        self.Manga_name = QLabel(self.centralwidget)
        self.Manga_name.setObjectName(u"Manga_name")
        self.Manga_name.setStyleSheet(u"color: #a245b3;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 20pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.horizontalLayout_2.addWidget(self.Manga_name)

        self.horizontalLayout_2.setStretch(1, 1)

        self.verticalLayout.addLayout(self.horizontalLayout_2)

        self.description = QTextBrowser(self.centralwidget)
        self.description.setObjectName(u"description")

        self.verticalLayout.addWidget(self.description)

        self.tabWidget = QTabWidget(self.centralwidget)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tabWidget.setStyleSheet(u"QTabWidget {\n"
"                                background-color: #b862c6;\n"
"                                color:#e53935;\n"
"                                }\n"
"\n"
"                                QTabBar::tab {\n"
"                                color: #EEEEEE;\n"
"                                background-color:#b862c6;\n"
"                                padding: 10px;\n"
"                                }\n"
"\n"
"                                QTabBar::tab:selected {\n"
"                                background-color: #a245b3;\n"
"                                }\n"
"\n"
"                                QTabBar::tab:pressed {\n"
"                                background-color: #A91D3A;\n"
"                                }\n"
"                            ")
        self.all_Chapters = QWidget()
        self.all_Chapters.setObjectName(u"all_Chapters")
        self.gridLayout = QGridLayout(self.all_Chapters)
        self.gridLayout.setObjectName(u"gridLayout")
        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.search_chapters = QLineEdit(self.all_Chapters)
        self.search_chapters.setObjectName(u"search_chapters")
        self.search_chapters.setStyleSheet(u"background-color:#b862c6;\n"
"color: #F4EBDB;border-radius: 7px;\n"
"font-size: 15pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_2.addWidget(self.search_chapters)

        self.RegChapters = QPushButton(self.all_Chapters)
        self.RegChapters.setObjectName(u"RegChapters")
        self.RegChapters.setStyleSheet(u"\n"
"                                                                                                QPushButton{\n"
"                                                                                                color: rgb(255, 255,\n"
"                                                                                                255);\n"
"                                                                                                background-color:#b862c6;\n"
"                                                                                                border: 1px solid\n"
"                                                                                                rgba(255,255,255,40);\n"
"                                                                                                border-radius:7px;\n"
"                                                                                                width: 230;\n"
"                                                                                   "
                        "             height: 50;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:hover{\n"
"                                                                                                background-color:\n"
"                                                                                                #a245b3;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:pressed{\n"
"                                                                                                background-color:#b862c6;\n"
"                                                                                                }\n"
"                                                                                            ")

        self.verticalLayout_2.addWidget(self.RegChapters)

        self.RedChapters = QPushButton(self.all_Chapters)
        self.RedChapters.setObjectName(u"RedChapters")
        self.RedChapters.setStyleSheet(u"\n"
"                                                                                                QPushButton{\n"
"                                                                                                color: rgb(255, 255,\n"
"                                                                                                255);\n"
"                                                                                                background-color:#b862c6;\n"
"                                                                                                border: 1px solid\n"
"                                                                                                rgba(255,255,255,40);\n"
"                                                                                                border-radius:7px;\n"
"                                                                                                width: 230;\n"
"                                                                                   "
                        "             height: 50;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:hover{\n"
"                                                                                                background-color:\n"
"                                                                                                #a245b3;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:pressed{\n"
"                                                                                                background-color:#b862c6;\n"
"                                                                                                }\n"
"                                                                                            ")

        self.verticalLayout_2.addWidget(self.RedChapters)

        self.DelChapters = QPushButton(self.all_Chapters)
        self.DelChapters.setObjectName(u"DelChapters")
        self.DelChapters.setStyleSheet(u"\n"
"                                                                                                QPushButton{\n"
"                                                                                                color: rgb(255, 255,\n"
"                                                                                                255);\n"
"                                                                                                background-color:#b862c6;\n"
"                                                                                                border: 1px solid\n"
"                                                                                                rgba(255,255,255,40);\n"
"                                                                                                border-radius:7px;\n"
"                                                                                                width: 230;\n"
"                                                                                   "
                        "             height: 50;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:hover{\n"
"                                                                                                background-color:\n"
"                                                                                                #a245b3;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:pressed{\n"
"                                                                                                background-color:#b862c6;\n"
"                                                                                                }\n"
"                                                                                            ")

        self.verticalLayout_2.addWidget(self.DelChapters)

        self.ExelChapters = QPushButton(self.all_Chapters)
        self.ExelChapters.setObjectName(u"ExelChapters")
        self.ExelChapters.setStyleSheet(u"\n"
"                                                                                                QPushButton{\n"
"                                                                                                color: rgb(255, 255,\n"
"                                                                                                255);\n"
"                                                                                                background-color:#b862c6;\n"
"                                                                                                border: 1px solid\n"
"                                                                                                rgba(255,255,255,40);\n"
"                                                                                                border-radius:7px;\n"
"                                                                                                width: 230;\n"
"                                                                                   "
                        "             height: 50;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:hover{\n"
"                                                                                                background-color:\n"
"                                                                                                #a245b3;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:pressed{\n"
"                                                                                                background-color:#b862c6;\n"
"                                                                                                }\n"
"                                                                                            ")

        self.verticalLayout_2.addWidget(self.ExelChapters)

        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.frame = QFrame(self.all_Chapters)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)

        self.verticalLayout_4.addWidget(self.frame)


        self.verticalLayout_2.addLayout(self.verticalLayout_4)


        self.horizontalLayout_3.addLayout(self.verticalLayout_2)

        self.ChaptersBd = QTableView(self.all_Chapters)
        self.ChaptersBd.setObjectName(u"ChaptersBd")

        self.horizontalLayout_3.addWidget(self.ChaptersBd)

        self.horizontalLayout_3.setStretch(0, 1)
        self.horizontalLayout_3.setStretch(1, 15)

        self.gridLayout.addLayout(self.horizontalLayout_3, 0, 0, 1, 1)

        self.tabWidget.addTab(self.all_Chapters, "")
        self.tab_4 = QWidget()
        self.tab_4.setObjectName(u"tab_4")
        self.gridLayout_3 = QGridLayout(self.tab_4)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.Released_ChaptersBd = QTableView(self.tab_4)
        self.Released_ChaptersBd.setObjectName(u"Released_ChaptersBd")

        self.horizontalLayout.addWidget(self.Released_ChaptersBd)


        self.gridLayout_3.addLayout(self.horizontalLayout, 0, 0, 1, 1)

        self.tabWidget.addTab(self.tab_4, "")
        self.tab_5 = QWidget()
        self.tab_5.setObjectName(u"tab_5")
        self.gridLayout_4 = QGridLayout(self.tab_5)
        self.gridLayout_4.setObjectName(u"gridLayout_4")
        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.Unreleased_chaptersBd = QTableView(self.tab_5)
        self.Unreleased_chaptersBd.setObjectName(u"Unreleased_chaptersBd")

        self.horizontalLayout_4.addWidget(self.Unreleased_chaptersBd)


        self.gridLayout_4.addLayout(self.horizontalLayout_4, 0, 0, 1, 1)

        self.tabWidget.addTab(self.tab_5, "")

        self.verticalLayout.addWidget(self.tabWidget)

        self.verticalLayout.setStretch(0, 1)
        self.verticalLayout.setStretch(1, 2)
        self.verticalLayout.setStretch(2, 15)

        self.gridLayout_2.addLayout(self.verticalLayout, 0, 0, 1, 1)

        ChaptersWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(ChaptersWindow)

        self.tabWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(ChaptersWindow)
    # setupUi

    def retranslateUi(self, ChaptersWindow):
        ChaptersWindow.setWindowTitle(QCoreApplication.translate("ChaptersWindow", u"MainWindow", None))
        self.label_2.setText(QCoreApplication.translate("ChaptersWindow", u"\u041c\u0430\u043d\u0433\u0430", None))
        self.Manga_name.setText("")
        self.description.setHtml(QCoreApplication.translate("ChaptersWindow", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Noto Sans SC'; font-size:9pt; font-weight:400; font-style:normal;\">\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; background-color:#ffffff;\"><br /></p></body></html>", None))
        self.search_chapters.setText("")
        self.search_chapters.setPlaceholderText(QCoreApplication.translate("ChaptersWindow", u"\u0412\u0432\u0435\u0434\u0438\u0442\u0435 \u043d\u0430\u0437\u0432\u0430\u043d\u0438\u0435", None))
        self.RegChapters.setText(QCoreApplication.translate("ChaptersWindow", u"\u0414\u043e\u0431\u0430\u0432\u043b\u0435\u043d\u0438\u0435", None))
        self.RedChapters.setText(QCoreApplication.translate("ChaptersWindow", u"\u0420\u0435\u0434\u0430\u043a\u0442\u0438\u0440\u043e\u0432\u0430\u043d\u0438\u0435", None))
        self.DelChapters.setText(QCoreApplication.translate("ChaptersWindow", u"\u0423\u0434\u0430\u043b\u0435\u043d\u0438\u0435", None))
        self.ExelChapters.setText(QCoreApplication.translate("ChaptersWindow", u"\u0412\u044b\u0432\u0435\u0441\u0442\u0438 \u0432 Ecxel", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.all_Chapters), QCoreApplication.translate("ChaptersWindow", u"\u0412\u0441\u0435 \u0433\u043b\u0430\u0432\u044b", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_4), QCoreApplication.translate("ChaptersWindow", u"\u0412\u044b\u043f\u0443\u0449\u0435\u043d\u043d\u044b\u0435 \u0433\u043b\u0430\u0432\u044b", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_5), QCoreApplication.translate("ChaptersWindow", u"\u041d\u0435\u0432\u044b\u043f\u0443\u0449\u0435\u043d\u043d\u044b\u0435 \u0433\u043b\u0430\u0432\u044b", None))
    # retranslateUi


# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'regManga.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QFrame,
    QGridLayout, QHBoxLayout, QLabel, QLineEdit,
    QMainWindow, QPlainTextEdit, QPushButton, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)

class Ui_RegManga(object):
    def setupUi(self, RegManga):
        if not RegManga.objectName():
            RegManga.setObjectName(u"RegManga")
        RegManga.resize(550, 700)
        RegManga.setStyleSheet(u"font-family: Noto Sans SC;\n"
"                background-color: #fffff\n"
"            ")
        self.centralwidget = QWidget(RegManga)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout_2 = QGridLayout(self.centralwidget)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        self.label.setStyleSheet(u"color: #269b8f;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 25pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.verticalLayout.addWidget(self.label)

        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_9 = QVBoxLayout()
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.title = QLineEdit(self.centralwidget)
        self.title.setObjectName(u"title")
        self.title.setStyleSheet(u"background-color: #269b8f;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_9.addWidget(self.title)


        self.verticalLayout_2.addLayout(self.verticalLayout_9)

        self.verticalLayout_8 = QVBoxLayout()
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.author_id = QComboBox(self.centralwidget)
        self.author_id.setObjectName(u"author_id")
        self.author_id.setStyleSheet(u"background-color: #269b8f;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_8.addWidget(self.author_id)


        self.verticalLayout_2.addLayout(self.verticalLayout_8)

        self.verticalLayout_7 = QVBoxLayout()
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.journal_id = QComboBox(self.centralwidget)
        self.journal_id.setObjectName(u"journal_id")
        self.journal_id.setStyleSheet(u"background-color: #269b8f;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_7.addWidget(self.journal_id)


        self.verticalLayout_2.addLayout(self.verticalLayout_7)

        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.status = QComboBox(self.centralwidget)
        self.status.addItem("")
        self.status.addItem("")
        self.status.addItem("")
        self.status.setObjectName(u"status")
        self.status.setStyleSheet(u"background-color: #269b8f;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.status)


        self.verticalLayout_2.addLayout(self.verticalLayout_5)

        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.genres = QLineEdit(self.centralwidget)
        self.genres.setObjectName(u"genres")
        self.genres.setStyleSheet(u"background-color: #269b8f;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_4.addWidget(self.genres)


        self.verticalLayout_2.addLayout(self.verticalLayout_4)

        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.age_rating = QComboBox(self.centralwidget)
        self.age_rating.addItem("")
        self.age_rating.addItem("")
        self.age_rating.addItem("")
        self.age_rating.addItem("")
        self.age_rating.addItem("")
        self.age_rating.setObjectName(u"age_rating")
        self.age_rating.setStyleSheet(u"background-color: #269b8f;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_3.addWidget(self.age_rating)


        self.verticalLayout_2.addLayout(self.verticalLayout_3)


        self.verticalLayout.addLayout(self.verticalLayout_2)

        self.verticalLayout_12 = QVBoxLayout()
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.label_2 = QLabel(self.centralwidget)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setStyleSheet(u"color: #269b8f;\n"
"font-weight: bold;\n"
"font-size: 15pt;\n"
"background-color: none;\n"
"border: none;\n"
"                                                                                ")

        self.verticalLayout_12.addWidget(self.label_2)

        self.release_date = QDateEdit(self.centralwidget)
        self.release_date.setObjectName(u"release_date")
        self.release_date.setStyleSheet(u"background-color: #269b8f;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_12.addWidget(self.release_date)

        self.label_3 = QLabel(self.centralwidget)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setStyleSheet(u"color: #269b8f;\n"
"font-weight: bold;\n"
"font-size: 15pt;\n"
"background-color: none;\n"
"border: none;\n"
"                                                                                ")

        self.verticalLayout_12.addWidget(self.label_3)

        self.description = QPlainTextEdit(self.centralwidget)
        self.description.setObjectName(u"description")
        self.description.setStyleSheet(u"background-color: #269b8f;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_12.addWidget(self.description)


        self.verticalLayout.addLayout(self.verticalLayout_12)

        self.verticalLayout.setStretch(0, 1)
        self.verticalLayout.setStretch(1, 15)

        self.gridLayout_2.addLayout(self.verticalLayout, 0, 0, 1, 1)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.frame = QFrame(self.centralwidget)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)

        self.horizontalLayout.addWidget(self.frame)

        self.save_manga = QPushButton(self.centralwidget)
        self.save_manga.setObjectName(u"save_manga")
        self.save_manga.setStyleSheet(u"\n"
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

        self.horizontalLayout.addWidget(self.save_manga)

        self.frame_2 = QFrame(self.centralwidget)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Shadow.Raised)

        self.horizontalLayout.addWidget(self.frame_2)

        self.horizontalLayout.setStretch(0, 2)
        self.horizontalLayout.setStretch(1, 3)
        self.horizontalLayout.setStretch(2, 2)

        self.gridLayout_2.addLayout(self.horizontalLayout, 2, 0, 1, 1)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_2.addItem(self.verticalSpacer, 1, 0, 1, 1)

        RegManga.setCentralWidget(self.centralwidget)

        self.retranslateUi(RegManga)

        QMetaObject.connectSlotsByName(RegManga)
    # setupUi

    def retranslateUi(self, RegManga):
        RegManga.setWindowTitle(QCoreApplication.translate("RegManga", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("RegManga", u"<html><head/><body><p align=\"center\">\u041c\u0430\u043d\u0433\u0430</p></body></html>", None))
        self.title.setPlaceholderText(QCoreApplication.translate("RegManga", u"\u041d\u0430\u0437\u0432\u0430\u043d\u0438\u0435 ", None))
        self.author_id.setPlaceholderText(QCoreApplication.translate("RegManga", u"\u0410\u0432\u0442\u043e\u0440", None))
        self.journal_id.setPlaceholderText(QCoreApplication.translate("RegManga", u"\u0416\u0443\u0440\u043d\u0430\u043b", None))
        self.status.setItemText(0, QCoreApplication.translate("RegManga", u"\u0432\u044b\u043f\u0443\u0441\u043a\u0430\u0435\u0442\u0441\u044f", None))
        self.status.setItemText(1, QCoreApplication.translate("RegManga", u"\u0437\u0430\u0432\u0435\u0440\u0448\u0435\u043d\u043e", None))
        self.status.setItemText(2, QCoreApplication.translate("RegManga", u"\u0432\u0430\u043d\u0448\u043e\u0442", None))

        self.status.setPlaceholderText(QCoreApplication.translate("RegManga", u"\u0421\u0442\u0430\u0442\u0443\u0441", None))
        self.genres.setPlaceholderText(QCoreApplication.translate("RegManga", u"\u0416\u0430\u043d\u0440\u044b", None))
        self.age_rating.setItemText(0, QCoreApplication.translate("RegManga", u"0+", None))
        self.age_rating.setItemText(1, QCoreApplication.translate("RegManga", u"6+", None))
        self.age_rating.setItemText(2, QCoreApplication.translate("RegManga", u"12+", None))
        self.age_rating.setItemText(3, QCoreApplication.translate("RegManga", u"16+", None))
        self.age_rating.setItemText(4, QCoreApplication.translate("RegManga", u"18+", None))

        self.age_rating.setPlaceholderText(QCoreApplication.translate("RegManga", u"\u0412\u043e\u0437\u0440\u0430\u0441\u0442\u043d\u043e\u0439 \u0440\u0435\u0439\u0442\u0438\u043d\u0433", None))
        self.label_2.setText(QCoreApplication.translate("RegManga", u"\u0414\u0430\u0442\u0430 \u0440\u0435\u043b\u0438\u0437\u0430:", None))
        self.label_3.setText(QCoreApplication.translate("RegManga", u"\u041e\u043f\u0438\u0441\u0430\u043d\u0438\u0435:", None))
        self.description.setPlainText("")
        self.save_manga.setText(QCoreApplication.translate("RegManga", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c", None))
    # retranslateUi


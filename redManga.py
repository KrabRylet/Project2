# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'redManga.ui'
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

class Ui_RedManga(object):
    def setupUi(self, RedManga):
        if not RedManga.objectName():
            RedManga.setObjectName(u"RedManga")
        RedManga.resize(550, 700)
        RedManga.setStyleSheet(u"font-family: Noto Sans SC;\n"
"                background-color: #fffff\n"
"            ")
        self.centralwidget = QWidget(RedManga)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout_2 = QGridLayout(self.centralwidget)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.frame = QFrame(self.centralwidget)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)

        self.horizontalLayout.addWidget(self.frame)

        self.save_mangaR = QPushButton(self.centralwidget)
        self.save_mangaR.setObjectName(u"save_mangaR")
        self.save_mangaR.setStyleSheet(u"\n"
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

        self.horizontalLayout.addWidget(self.save_mangaR)

        self.frame_2 = QFrame(self.centralwidget)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Shadow.Raised)

        self.horizontalLayout.addWidget(self.frame_2)

        self.horizontalLayout.setStretch(0, 2)
        self.horizontalLayout.setStretch(1, 3)
        self.horizontalLayout.setStretch(2, 2)

        self.gridLayout_2.addLayout(self.horizontalLayout, 2, 0, 1, 1)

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
        self.titleR = QLineEdit(self.centralwidget)
        self.titleR.setObjectName(u"titleR")
        self.titleR.setStyleSheet(u"background-color: #269b8f;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_9.addWidget(self.titleR)


        self.verticalLayout_2.addLayout(self.verticalLayout_9)

        self.verticalLayout_8 = QVBoxLayout()
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.author_idR = QComboBox(self.centralwidget)
        self.author_idR.setObjectName(u"author_idR")
        self.author_idR.setStyleSheet(u"background-color:#269b8f;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_8.addWidget(self.author_idR)


        self.verticalLayout_2.addLayout(self.verticalLayout_8)

        self.verticalLayout_7 = QVBoxLayout()
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.journal_idR = QComboBox(self.centralwidget)
        self.journal_idR.setObjectName(u"journal_idR")
        self.journal_idR.setStyleSheet(u"background-color:#269b8f;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_7.addWidget(self.journal_idR)


        self.verticalLayout_2.addLayout(self.verticalLayout_7)

        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.statusR = QComboBox(self.centralwidget)
        self.statusR.addItem("")
        self.statusR.addItem("")
        self.statusR.addItem("")
        self.statusR.setObjectName(u"statusR")
        self.statusR.setStyleSheet(u"background-color:#269b8f;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.statusR)


        self.verticalLayout_2.addLayout(self.verticalLayout_5)

        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.genresR = QLineEdit(self.centralwidget)
        self.genresR.setObjectName(u"genresR")
        self.genresR.setStyleSheet(u"background-color: #269b8f;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_4.addWidget(self.genresR)


        self.verticalLayout_2.addLayout(self.verticalLayout_4)

        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.age_ratingR = QComboBox(self.centralwidget)
        self.age_ratingR.addItem("")
        self.age_ratingR.addItem("")
        self.age_ratingR.addItem("")
        self.age_ratingR.addItem("")
        self.age_ratingR.addItem("")
        self.age_ratingR.setObjectName(u"age_ratingR")
        self.age_ratingR.setStyleSheet(u"background-color:#269b8f;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_3.addWidget(self.age_ratingR)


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

        self.release_dateR = QDateEdit(self.centralwidget)
        self.release_dateR.setObjectName(u"release_dateR")
        self.release_dateR.setStyleSheet(u"background-color: #269b8f;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_12.addWidget(self.release_dateR)

        self.label_3 = QLabel(self.centralwidget)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setStyleSheet(u"color: #269b8f;\n"
"font-weight: bold;\n"
"font-size: 15pt;\n"
"background-color: none;\n"
"border: none;\n"
"                                                                                ")

        self.verticalLayout_12.addWidget(self.label_3)

        self.descriptionR = QPlainTextEdit(self.centralwidget)
        self.descriptionR.setObjectName(u"descriptionR")
        self.descriptionR.setStyleSheet(u"background-color: #269b8f;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_12.addWidget(self.descriptionR)


        self.verticalLayout.addLayout(self.verticalLayout_12)

        self.verticalLayout.setStretch(0, 1)
        self.verticalLayout.setStretch(1, 15)

        self.gridLayout_2.addLayout(self.verticalLayout, 0, 0, 1, 1)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_2.addItem(self.verticalSpacer, 1, 0, 1, 1)

        RedManga.setCentralWidget(self.centralwidget)

        self.retranslateUi(RedManga)

        QMetaObject.connectSlotsByName(RedManga)
    # setupUi

    def retranslateUi(self, RedManga):
        RedManga.setWindowTitle(QCoreApplication.translate("RedManga", u"MainWindow", None))
        self.save_mangaR.setText(QCoreApplication.translate("RedManga", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c", None))
        self.label.setText(QCoreApplication.translate("RedManga", u"<html><head/><body><p align=\"center\">\u041c\u0430\u043d\u0433\u0430</p></body></html>", None))
        self.titleR.setPlaceholderText(QCoreApplication.translate("RedManga", u"\u041d\u0430\u0437\u0432\u0430\u043d\u0438\u0435 ", None))
        self.author_idR.setPlaceholderText(QCoreApplication.translate("RedManga", u"\u0410\u0432\u0442\u043e\u0440", None))
        self.journal_idR.setPlaceholderText(QCoreApplication.translate("RedManga", u"\u0416\u0443\u0440\u043d\u0430\u043b", None))
        self.statusR.setItemText(0, QCoreApplication.translate("RedManga", u"\u0432\u044b\u043f\u0443\u0441\u043a\u0430\u0435\u0442\u0441\u044f", None))
        self.statusR.setItemText(1, QCoreApplication.translate("RedManga", u"\u0437\u0430\u0432\u0435\u0440\u0448\u0435\u043d\u043e", None))
        self.statusR.setItemText(2, QCoreApplication.translate("RedManga", u"\u0432\u0430\u043d\u0448\u043e\u0442", None))

        self.statusR.setPlaceholderText(QCoreApplication.translate("RedManga", u"\u0421\u0442\u0430\u0442\u0443\u0441", None))
        self.genresR.setPlaceholderText(QCoreApplication.translate("RedManga", u"\u0416\u0430\u043d\u0440\u044b", None))
        self.age_ratingR.setItemText(0, QCoreApplication.translate("RedManga", u"0+", None))
        self.age_ratingR.setItemText(1, QCoreApplication.translate("RedManga", u"6+", None))
        self.age_ratingR.setItemText(2, QCoreApplication.translate("RedManga", u"12+", None))
        self.age_ratingR.setItemText(3, QCoreApplication.translate("RedManga", u"16+", None))
        self.age_ratingR.setItemText(4, QCoreApplication.translate("RedManga", u"18+", None))

        self.age_ratingR.setPlaceholderText(QCoreApplication.translate("RedManga", u"\u0412\u043e\u0437\u0440\u0430\u0441\u0442\u043d\u043e\u0439 \u0440\u0435\u0439\u0442\u0438\u043d\u0433", None))
        self.label_2.setText(QCoreApplication.translate("RedManga", u"\u0414\u0430\u0442\u0430 \u0440\u0435\u043b\u0438\u0437\u0430:", None))
        self.label_3.setText(QCoreApplication.translate("RedManga", u"\u041e\u043f\u0438\u0441\u0430\u043d\u0438\u0435:", None))
        self.descriptionR.setPlainText("")
    # retranslateUi


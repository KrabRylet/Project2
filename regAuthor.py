# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'regAuthor.ui'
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
    QLabel, QLineEdit, QMainWindow, QPushButton,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)

class Ui_RegAuthor(object):
    def setupUi(self, RegAuthor):
        if not RegAuthor.objectName():
            RegAuthor.setObjectName(u"RegAuthor")
        RegAuthor.resize(550, 700)
        RegAuthor.setStyleSheet(u"font-family: Noto Sans SC;\n"
"                background-color: #fffff\n"
"            ")
        self.centralwidget = QWidget(RegAuthor)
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

        self.save_author = QPushButton(self.centralwidget)
        self.save_author.setObjectName(u"save_author")
        self.save_author.setStyleSheet(u"\n"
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

        self.horizontalLayout.addWidget(self.save_author)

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
        self.label.setStyleSheet(u"color: #a3a82c;\n"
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
        self.nickname = QLineEdit(self.centralwidget)
        self.nickname.setObjectName(u"nickname")
        self.nickname.setStyleSheet(u"background-color: #a3a82c;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_9.addWidget(self.nickname)


        self.verticalLayout_2.addLayout(self.verticalLayout_9)

        self.verticalLayout_8 = QVBoxLayout()
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.name = QLineEdit(self.centralwidget)
        self.name.setObjectName(u"name")
        self.name.setStyleSheet(u"background-color: #a3a82c;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_8.addWidget(self.name)


        self.verticalLayout_2.addLayout(self.verticalLayout_8)

        self.verticalLayout_7 = QVBoxLayout()
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.surname = QLineEdit(self.centralwidget)
        self.surname.setObjectName(u"surname")
        self.surname.setStyleSheet(u"background-color: #a3a82c;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_7.addWidget(self.surname)


        self.verticalLayout_2.addLayout(self.verticalLayout_7)

        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.patronymic = QLineEdit(self.centralwidget)
        self.patronymic.setObjectName(u"patronymic")
        self.patronymic.setStyleSheet(u"background-color: #a3a82c;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.patronymic)


        self.verticalLayout_2.addLayout(self.verticalLayout_5)

        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.country = QLineEdit(self.centralwidget)
        self.country.setObjectName(u"country")
        self.country.setStyleSheet(u"background-color: #a3a82c;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_4.addWidget(self.country)


        self.verticalLayout_2.addLayout(self.verticalLayout_4)

        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.mail = QLineEdit(self.centralwidget)
        self.mail.setObjectName(u"mail")
        self.mail.setStyleSheet(u"background-color: #a3a82c;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_3.addWidget(self.mail)


        self.verticalLayout_2.addLayout(self.verticalLayout_3)


        self.verticalLayout.addLayout(self.verticalLayout_2)

        self.verticalLayout_12 = QVBoxLayout()
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.phone_number = QLineEdit(self.centralwidget)
        self.phone_number.setObjectName(u"phone_number")
        self.phone_number.setStyleSheet(u"background-color: #a3a82c;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_12.addWidget(self.phone_number)


        self.verticalLayout.addLayout(self.verticalLayout_12)

        self.verticalLayout.setStretch(0, 1)
        self.verticalLayout.setStretch(1, 15)

        self.gridLayout_2.addLayout(self.verticalLayout, 0, 0, 1, 1)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_2.addItem(self.verticalSpacer, 1, 0, 1, 1)

        RegAuthor.setCentralWidget(self.centralwidget)

        self.retranslateUi(RegAuthor)

        QMetaObject.connectSlotsByName(RegAuthor)
    # setupUi

    def retranslateUi(self, RegAuthor):
        RegAuthor.setWindowTitle(QCoreApplication.translate("RegAuthor", u"MainWindow", None))
        self.save_author.setText(QCoreApplication.translate("RegAuthor", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c", None))
        self.label.setText(QCoreApplication.translate("RegAuthor", u"<html><head/><body><p align=\"center\">\u0410\u0432\u0442\u043e\u0440</p></body></html>", None))
        self.nickname.setPlaceholderText(QCoreApplication.translate("RegAuthor", u"\u041f\u0441\u0435\u0432\u0434\u043e\u043d\u0438\u043c ", None))
        self.name.setPlaceholderText(QCoreApplication.translate("RegAuthor", u"\u0418\u043c\u044f", None))
        self.surname.setPlaceholderText(QCoreApplication.translate("RegAuthor", u"\u0424\u0430\u043c\u0438\u043b\u0438\u044f", None))
        self.patronymic.setPlaceholderText(QCoreApplication.translate("RegAuthor", u"\u041e\u0442\u0447\u0435\u0441\u0442\u0432\u043e", None))
        self.country.setPlaceholderText(QCoreApplication.translate("RegAuthor", u"\u0421\u0442\u0440\u0430\u043d\u0430", None))
        self.mail.setPlaceholderText(QCoreApplication.translate("RegAuthor", u"Email", None))
        self.phone_number.setPlaceholderText(QCoreApplication.translate("RegAuthor", u"\u0422\u0435\u043b\u0435\u0444\u043e\u043d", None))
    # retranslateUi


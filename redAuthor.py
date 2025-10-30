# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'redAuthor.ui'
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

class Ui_RedAuthor(object):
    def setupUi(self, RedAuthor):
        if not RedAuthor.objectName():
            RedAuthor.setObjectName(u"RedAuthor")
        RedAuthor.resize(550, 700)
        RedAuthor.setStyleSheet(u"font-family: Noto Sans SC;\n"
"                background-color: #fffff\n"
"            ")
        self.centralwidget = QWidget(RedAuthor)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout_2 = QGridLayout(self.centralwidget)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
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
        self.nicknameR = QLineEdit(self.centralwidget)
        self.nicknameR.setObjectName(u"nicknameR")
        self.nicknameR.setStyleSheet(u"background-color: #a3a82c;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_9.addWidget(self.nicknameR)


        self.verticalLayout_2.addLayout(self.verticalLayout_9)

        self.verticalLayout_8 = QVBoxLayout()
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.nameR = QLineEdit(self.centralwidget)
        self.nameR.setObjectName(u"nameR")
        self.nameR.setStyleSheet(u"background-color: #a3a82c;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_8.addWidget(self.nameR)


        self.verticalLayout_2.addLayout(self.verticalLayout_8)

        self.verticalLayout_7 = QVBoxLayout()
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.surnameR = QLineEdit(self.centralwidget)
        self.surnameR.setObjectName(u"surnameR")
        self.surnameR.setStyleSheet(u"background-color: #a3a82c;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_7.addWidget(self.surnameR)


        self.verticalLayout_2.addLayout(self.verticalLayout_7)

        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.patronymicR = QLineEdit(self.centralwidget)
        self.patronymicR.setObjectName(u"patronymicR")
        self.patronymicR.setStyleSheet(u"background-color: #a3a82c;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.patronymicR)


        self.verticalLayout_2.addLayout(self.verticalLayout_5)

        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.countryR = QLineEdit(self.centralwidget)
        self.countryR.setObjectName(u"countryR")
        self.countryR.setStyleSheet(u"background-color: #a3a82c;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_4.addWidget(self.countryR)


        self.verticalLayout_2.addLayout(self.verticalLayout_4)

        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.mailR = QLineEdit(self.centralwidget)
        self.mailR.setObjectName(u"mailR")
        self.mailR.setStyleSheet(u"background-color: #a3a82c;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_3.addWidget(self.mailR)


        self.verticalLayout_2.addLayout(self.verticalLayout_3)


        self.verticalLayout.addLayout(self.verticalLayout_2)

        self.verticalLayout_12 = QVBoxLayout()
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.phone_numberR = QLineEdit(self.centralwidget)
        self.phone_numberR.setObjectName(u"phone_numberR")
        self.phone_numberR.setStyleSheet(u"background-color: #a3a82c;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_12.addWidget(self.phone_numberR)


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

        self.save_authorR = QPushButton(self.centralwidget)
        self.save_authorR.setObjectName(u"save_authorR")
        self.save_authorR.setStyleSheet(u"\n"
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

        self.horizontalLayout.addWidget(self.save_authorR)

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

        RedAuthor.setCentralWidget(self.centralwidget)

        self.retranslateUi(RedAuthor)

        QMetaObject.connectSlotsByName(RedAuthor)
    # setupUi

    def retranslateUi(self, RedAuthor):
        RedAuthor.setWindowTitle(QCoreApplication.translate("RedAuthor", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("RedAuthor", u"<html><head/><body><p align=\"center\">\u0410\u0432\u0442\u043e\u0440</p></body></html>", None))
        self.nicknameR.setPlaceholderText(QCoreApplication.translate("RedAuthor", u"\u041f\u0441\u0435\u0432\u0434\u043e\u043d\u0438\u043c ", None))
        self.nameR.setPlaceholderText(QCoreApplication.translate("RedAuthor", u"\u0418\u043c\u044f", None))
        self.surnameR.setPlaceholderText(QCoreApplication.translate("RedAuthor", u"\u0424\u0430\u043c\u0438\u043b\u0438\u044f", None))
        self.patronymicR.setPlaceholderText(QCoreApplication.translate("RedAuthor", u"\u041e\u0442\u0447\u0435\u0441\u0442\u0432\u043e", None))
        self.countryR.setPlaceholderText(QCoreApplication.translate("RedAuthor", u"\u0421\u0442\u0440\u0430\u043d\u0430", None))
        self.mailR.setPlaceholderText(QCoreApplication.translate("RedAuthor", u"Email", None))
        self.phone_numberR.setPlaceholderText(QCoreApplication.translate("RedAuthor", u"\u0422\u0435\u043b\u0435\u0444\u043e\u043d", None))
        self.save_authorR.setText(QCoreApplication.translate("RedAuthor", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c", None))
    # retranslateUi


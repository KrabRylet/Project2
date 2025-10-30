# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'redLocalizations.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QGridLayout,
    QHBoxLayout, QLabel, QLineEdit, QMainWindow,
    QPushButton, QSizePolicy, QSpacerItem, QVBoxLayout,
    QWidget)

class Ui_RedLocalizations(object):
    def setupUi(self, RedLocalizations):
        if not RedLocalizations.objectName():
            RedLocalizations.setObjectName(u"RedLocalizations")
        RedLocalizations.resize(550, 700)
        RedLocalizations.setStyleSheet(u"font-family: Noto Sans SC;\n"
"                background-color: #fffff\n"
"            ")
        self.centralwidget = QWidget(RedLocalizations)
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

        self.save_localizationsR = QPushButton(self.centralwidget)
        self.save_localizationsR.setObjectName(u"save_localizationsR")
        self.save_localizationsR.setStyleSheet(u"\n"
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

        self.horizontalLayout.addWidget(self.save_localizationsR)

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
        self.label.setStyleSheet(u"color: #f69026;\n"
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
        self.mangaR = QComboBox(self.centralwidget)
        self.mangaR.setObjectName(u"mangaR")
        self.mangaR.setStyleSheet(u"background-color:#f69026;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_9.addWidget(self.mangaR)


        self.verticalLayout_2.addLayout(self.verticalLayout_9)

        self.verticalLayout_8 = QVBoxLayout()
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.journalR = QComboBox(self.centralwidget)
        self.journalR.setObjectName(u"journalR")
        self.journalR.setStyleSheet(u"background-color:#f69026;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_8.addWidget(self.journalR)


        self.verticalLayout_2.addLayout(self.verticalLayout_8)

        self.verticalLayout_7 = QVBoxLayout()
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.languageR = QLineEdit(self.centralwidget)
        self.languageR.setObjectName(u"languageR")
        self.languageR.setStyleSheet(u"background-color: #f69026;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_7.addWidget(self.languageR)


        self.verticalLayout_2.addLayout(self.verticalLayout_7)


        self.verticalLayout.addLayout(self.verticalLayout_2)

        self.verticalLayout.setStretch(0, 1)
        self.verticalLayout.setStretch(1, 15)

        self.gridLayout_2.addLayout(self.verticalLayout, 0, 0, 1, 1)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_2.addItem(self.verticalSpacer, 1, 0, 1, 1)

        RedLocalizations.setCentralWidget(self.centralwidget)

        self.retranslateUi(RedLocalizations)

        QMetaObject.connectSlotsByName(RedLocalizations)
    # setupUi

    def retranslateUi(self, RedLocalizations):
        RedLocalizations.setWindowTitle(QCoreApplication.translate("RedLocalizations", u"MainWindow", None))
        self.save_localizationsR.setText(QCoreApplication.translate("RedLocalizations", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c", None))
        self.label.setText(QCoreApplication.translate("RedLocalizations", u"<html><head/><body><p align=\"center\">\u041b\u043e\u043a\u0430\u043b\u0438\u0437\u0430\u0446\u0438\u044f</p></body></html>", None))
        self.mangaR.setPlaceholderText(QCoreApplication.translate("RedLocalizations", u"\u041c\u0430\u043d\u0433\u0430", None))
        self.journalR.setPlaceholderText(QCoreApplication.translate("RedLocalizations", u"\u0416\u0443\u0440\u043d\u0430\u043b", None))
        self.languageR.setPlaceholderText(QCoreApplication.translate("RedLocalizations", u"\u042f\u0437\u044b\u043a \u043f\u0435\u0440\u0435\u0432\u043e\u0434\u0430", None))
    # retranslateUi


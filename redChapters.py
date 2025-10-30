# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'redChapters.ui'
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
    QMainWindow, QPushButton, QSizePolicy, QSpacerItem,
    QVBoxLayout, QWidget)

class Ui_RedChapters(object):
    def setupUi(self, RedChapters):
        if not RedChapters.objectName():
            RedChapters.setObjectName(u"RedChapters")
        RedChapters.resize(550, 700)
        RedChapters.setStyleSheet(u"font-family: Noto Sans SC;\n"
"                background-color: #fffff\n"
"            ")
        self.centralwidget = QWidget(RedChapters)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout_2 = QGridLayout(self.centralwidget)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        self.label.setStyleSheet(u"color: #b862c6;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 25pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.verticalLayout.addWidget(self.label)

        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_8 = QVBoxLayout()
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.manga_idR = QComboBox(self.centralwidget)
        self.manga_idR.setObjectName(u"manga_idR")
        self.manga_idR.setStyleSheet(u"background-color:#b862c6;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_8.addWidget(self.manga_idR)


        self.verticalLayout_2.addLayout(self.verticalLayout_8)

        self.verticalLayout_7 = QVBoxLayout()
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.titleR = QLineEdit(self.centralwidget)
        self.titleR.setObjectName(u"titleR")
        self.titleR.setStyleSheet(u"background-color: #b862c6;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_7.addWidget(self.titleR)


        self.verticalLayout_2.addLayout(self.verticalLayout_7)

        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.volume_numR = QLineEdit(self.centralwidget)
        self.volume_numR.setObjectName(u"volume_numR")
        self.volume_numR.setStyleSheet(u"background-color: #b862c6;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.volume_numR)


        self.verticalLayout_2.addLayout(self.verticalLayout_5)

        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.chapter_numR = QLineEdit(self.centralwidget)
        self.chapter_numR.setObjectName(u"chapter_numR")
        self.chapter_numR.setStyleSheet(u"background-color: #b862c6;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_4.addWidget(self.chapter_numR)


        self.verticalLayout_2.addLayout(self.verticalLayout_4)

        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.statusR = QComboBox(self.centralwidget)
        self.statusR.addItem("")
        self.statusR.addItem("")
        self.statusR.setObjectName(u"statusR")
        self.statusR.setStyleSheet(u"background-color:#b862c6;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_3.addWidget(self.statusR)


        self.verticalLayout_2.addLayout(self.verticalLayout_3)


        self.verticalLayout.addLayout(self.verticalLayout_2)

        self.verticalLayout_12 = QVBoxLayout()
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.label_2 = QLabel(self.centralwidget)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setStyleSheet(u"color: #b862c6;\n"
"font-weight: bold;\n"
"font-size: 15pt;\n"
"background-color: none;\n"
"border: none;\n"
"                                                                                ")

        self.verticalLayout_12.addWidget(self.label_2)

        self.release_dateR = QDateEdit(self.centralwidget)
        self.release_dateR.setObjectName(u"release_dateR")
        self.release_dateR.setStyleSheet(u"background-color: #b862c6;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_12.addWidget(self.release_dateR)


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

        self.save_chaptersR = QPushButton(self.centralwidget)
        self.save_chaptersR.setObjectName(u"save_chaptersR")
        self.save_chaptersR.setStyleSheet(u"\n"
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

        self.horizontalLayout.addWidget(self.save_chaptersR)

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

        RedChapters.setCentralWidget(self.centralwidget)

        self.retranslateUi(RedChapters)

        QMetaObject.connectSlotsByName(RedChapters)
    # setupUi

    def retranslateUi(self, RedChapters):
        RedChapters.setWindowTitle(QCoreApplication.translate("RedChapters", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("RedChapters", u"<html><head/><body><p align=\"center\">\u0413\u043b\u0430\u0432\u0430</p></body></html>", None))
        self.manga_idR.setPlaceholderText(QCoreApplication.translate("RedChapters", u"\u041c\u0430\u043d\u0433\u0430", None))
        self.titleR.setPlaceholderText(QCoreApplication.translate("RedChapters", u"\u041d\u0430\u0437\u0432\u0430\u043d\u0438\u0435", None))
        self.volume_numR.setPlaceholderText(QCoreApplication.translate("RedChapters", u"\u0422\u043e\u043c", None))
        self.chapter_numR.setPlaceholderText(QCoreApplication.translate("RedChapters", u"\u0413\u043b\u0430\u0432\u0430", None))
        self.statusR.setItemText(0, QCoreApplication.translate("RedChapters", u"\u0432\u044b\u043f\u0443\u0449\u0435\u043d\u0430", None))
        self.statusR.setItemText(1, QCoreApplication.translate("RedChapters", u"\u043d\u0435 \u0432\u044b\u043f\u0443\u0449\u0435\u043d\u0430", None))

        self.statusR.setPlaceholderText(QCoreApplication.translate("RedChapters", u"\u0421\u0442\u0430\u0442\u0443\u0441", None))
        self.label_2.setText(QCoreApplication.translate("RedChapters", u"\u0414\u0430\u0442\u0430 \u0440\u0435\u043b\u0438\u0437\u0430:", None))
        self.save_chaptersR.setText(QCoreApplication.translate("RedChapters", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c", None))
    # retranslateUi


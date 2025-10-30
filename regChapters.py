# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'regChapters.ui'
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

class Ui_RegChapters(object):
    def setupUi(self, RegChapters):
        if not RegChapters.objectName():
            RegChapters.setObjectName(u"RegChapters")
        RegChapters.resize(550, 700)
        RegChapters.setStyleSheet(u"font-family: Noto Sans SC;\n"
"                background-color: #fffff\n"
"            ")
        self.centralwidget = QWidget(RegChapters)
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
        self.manga_id = QComboBox(self.centralwidget)
        self.manga_id.setObjectName(u"manga_id")
        self.manga_id.setStyleSheet(u"background-color:#b862c6;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_8.addWidget(self.manga_id)


        self.verticalLayout_2.addLayout(self.verticalLayout_8)

        self.verticalLayout_7 = QVBoxLayout()
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.title = QLineEdit(self.centralwidget)
        self.title.setObjectName(u"title")
        self.title.setStyleSheet(u"background-color: #b862c6;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_7.addWidget(self.title)


        self.verticalLayout_2.addLayout(self.verticalLayout_7)

        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.volume_num = QLineEdit(self.centralwidget)
        self.volume_num.setObjectName(u"volume_num")
        self.volume_num.setStyleSheet(u"background-color: #b862c6;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.volume_num)


        self.verticalLayout_2.addLayout(self.verticalLayout_5)

        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.chapter_num = QLineEdit(self.centralwidget)
        self.chapter_num.setObjectName(u"chapter_num")
        self.chapter_num.setStyleSheet(u"background-color: #b862c6;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_4.addWidget(self.chapter_num)


        self.verticalLayout_2.addLayout(self.verticalLayout_4)

        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.status = QComboBox(self.centralwidget)
        self.status.addItem("")
        self.status.addItem("")
        self.status.setObjectName(u"status")
        self.status.setStyleSheet(u"background-color:#b862c6;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_3.addWidget(self.status)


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

        self.release_date = QDateEdit(self.centralwidget)
        self.release_date.setObjectName(u"release_date")
        self.release_date.setStyleSheet(u"background-color: #b862c6;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_12.addWidget(self.release_date)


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

        self.save_chapters = QPushButton(self.centralwidget)
        self.save_chapters.setObjectName(u"save_chapters")
        self.save_chapters.setStyleSheet(u"\n"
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

        self.horizontalLayout.addWidget(self.save_chapters)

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

        RegChapters.setCentralWidget(self.centralwidget)

        self.retranslateUi(RegChapters)

        QMetaObject.connectSlotsByName(RegChapters)
    # setupUi

    def retranslateUi(self, RegChapters):
        RegChapters.setWindowTitle(QCoreApplication.translate("RegChapters", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("RegChapters", u"<html><head/><body><p align=\"center\">\u0413\u043b\u0430\u0432\u0430</p></body></html>", None))
        self.manga_id.setPlaceholderText(QCoreApplication.translate("RegChapters", u"\u041c\u0430\u043d\u0433\u0430", None))
        self.title.setPlaceholderText(QCoreApplication.translate("RegChapters", u"\u041d\u0430\u0437\u0432\u0430\u043d\u0438\u0435", None))
        self.volume_num.setPlaceholderText(QCoreApplication.translate("RegChapters", u"\u0422\u043e\u043c", None))
        self.chapter_num.setPlaceholderText(QCoreApplication.translate("RegChapters", u"\u0413\u043b\u0430\u0432\u0430", None))
        self.status.setItemText(0, QCoreApplication.translate("RegChapters", u"\u0432\u044b\u043f\u0443\u0449\u0435\u043d\u0430", None))
        self.status.setItemText(1, QCoreApplication.translate("RegChapters", u"\u043d\u0435 \u0432\u044b\u043f\u0443\u0449\u0435\u043d\u0430", None))

        self.status.setPlaceholderText(QCoreApplication.translate("RegChapters", u"\u0421\u0442\u0430\u0442\u0443\u0441", None))
        self.label_2.setText(QCoreApplication.translate("RegChapters", u"\u0414\u0430\u0442\u0430 \u0440\u0435\u043b\u0438\u0437\u0430:", None))
        self.save_chapters.setText(QCoreApplication.translate("RegChapters", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c", None))
    # retranslateUi


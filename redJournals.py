# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'redJournals.ui'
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

class Ui_RedJournals(object):
    def setupUi(self, RedJournals):
        if not RedJournals.objectName():
            RedJournals.setObjectName(u"RedJournals")
        RedJournals.resize(550, 700)
        RedJournals.setStyleSheet(u"font-family: Noto Sans SC;\n"
"                background-color: #fffff\n"
"            ")
        self.centralwidget = QWidget(RedJournals)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout_2 = QGridLayout(self.centralwidget)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        self.label.setStyleSheet(u"color: #de3d78;\n"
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
        self.titleR.setStyleSheet(u"background-color: #de3d78;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_9.addWidget(self.titleR)


        self.verticalLayout_2.addLayout(self.verticalLayout_9)

        self.verticalLayout_8 = QVBoxLayout()
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.issnR = QLineEdit(self.centralwidget)
        self.issnR.setObjectName(u"issnR")
        self.issnR.setStyleSheet(u"background-color:#de3d78;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_8.addWidget(self.issnR)


        self.verticalLayout_2.addLayout(self.verticalLayout_8)

        self.verticalLayout_7 = QVBoxLayout()
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.release_periodR = QComboBox(self.centralwidget)
        self.release_periodR.addItem("")
        self.release_periodR.addItem("")
        self.release_periodR.addItem("")
        self.release_periodR.setObjectName(u"release_periodR")
        self.release_periodR.setStyleSheet(u"background-color:#de3d78;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_7.addWidget(self.release_periodR)


        self.verticalLayout_2.addLayout(self.verticalLayout_7)

        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.statusR = QComboBox(self.centralwidget)
        self.statusR.addItem("")
        self.statusR.addItem("")
        self.statusR.addItem("")
        self.statusR.setObjectName(u"statusR")
        self.statusR.setStyleSheet(u"background-color:#de3d78;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.statusR)


        self.verticalLayout_2.addLayout(self.verticalLayout_5)

        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.countryR = QLineEdit(self.centralwidget)
        self.countryR.setObjectName(u"countryR")
        self.countryR.setStyleSheet(u"background-color: #de3d78;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_4.addWidget(self.countryR)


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
        self.age_ratingR.setStyleSheet(u"background-color:#de3d78;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_3.addWidget(self.age_ratingR)


        self.verticalLayout_2.addLayout(self.verticalLayout_3)


        self.verticalLayout.addLayout(self.verticalLayout_2)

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

        self.save_journalR = QPushButton(self.centralwidget)
        self.save_journalR.setObjectName(u"save_journalR")
        self.save_journalR.setStyleSheet(u"\n"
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

        self.horizontalLayout.addWidget(self.save_journalR)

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

        RedJournals.setCentralWidget(self.centralwidget)

        self.retranslateUi(RedJournals)

        QMetaObject.connectSlotsByName(RedJournals)
    # setupUi

    def retranslateUi(self, RedJournals):
        RedJournals.setWindowTitle(QCoreApplication.translate("RedJournals", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("RedJournals", u"<html><head/><body><p align=\"center\">\u0416\u0443\u0440\u043d\u0430\u043b</p></body></html>", None))
        self.titleR.setPlaceholderText(QCoreApplication.translate("RedJournals", u"\u041d\u0430\u0437\u0432\u0430\u043d\u0438\u0435 ", None))
        self.issnR.setPlaceholderText(QCoreApplication.translate("RedJournals", u"ISSN", None))
        self.release_periodR.setItemText(0, QCoreApplication.translate("RedJournals", u"\u0420\u0430\u0437\u043e\u0432\u044b\u0439", None))
        self.release_periodR.setItemText(1, QCoreApplication.translate("RedJournals", u"\u0415\u0436\u0435\u043d\u0435\u0434\u0435\u043b\u044c\u043d\u044b\u0439", None))
        self.release_periodR.setItemText(2, QCoreApplication.translate("RedJournals", u"\u0415\u0436\u0435\u043c\u0435\u0441\u044f\u0447\u043d\u044b\u0439", None))

        self.release_periodR.setPlaceholderText(QCoreApplication.translate("RedJournals", u"\u041f\u0435\u0440\u0438\u043e\u0434\u0438\u0447\u043d\u043e\u0441\u0442\u044c", None))
        self.statusR.setItemText(0, QCoreApplication.translate("RedJournals", u"\u0410\u043a\u0442\u0438\u0432\u0435\u043d", None))
        self.statusR.setItemText(1, QCoreApplication.translate("RedJournals", u"\u0417\u0430\u043a\u0440\u044b\u0442", None))
        self.statusR.setItemText(2, QCoreApplication.translate("RedJournals", u"\u041f\u0435\u0440\u0435\u0440\u044b\u0432", None))

        self.statusR.setPlaceholderText(QCoreApplication.translate("RedJournals", u"\u0421\u0442\u0430\u0442\u0443\u0441", None))
        self.countryR.setPlaceholderText(QCoreApplication.translate("RedJournals", u"\u0421\u0442\u0440\u0430\u043d\u0430", None))
        self.age_ratingR.setItemText(0, QCoreApplication.translate("RedJournals", u"0+", None))
        self.age_ratingR.setItemText(1, QCoreApplication.translate("RedJournals", u"6+", None))
        self.age_ratingR.setItemText(2, QCoreApplication.translate("RedJournals", u"12+", None))
        self.age_ratingR.setItemText(3, QCoreApplication.translate("RedJournals", u"16+", None))
        self.age_ratingR.setItemText(4, QCoreApplication.translate("RedJournals", u"18+", None))

        self.age_ratingR.setPlaceholderText(QCoreApplication.translate("RedJournals", u"\u0412\u043e\u0437\u0440\u0430\u0441\u0442\u043d\u043e\u0439 \u0440\u0435\u0439\u0442\u0438\u043d\u0433", None))
        self.save_journalR.setText(QCoreApplication.translate("RedJournals", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c", None))
    # retranslateUi


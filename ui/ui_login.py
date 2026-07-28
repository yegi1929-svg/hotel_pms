# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'login.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QFrame, QLabel,
    QLineEdit, QMainWindow, QPushButton, QSizePolicy,
    QWidget)

class Ui_login(object):
    def setupUi(self, login):
        if not login.objectName():
            login.setObjectName(u"login")
        login.resize(500, 700)
        self.centralwidget = QWidget(login)
        self.centralwidget.setObjectName(u"centralwidget")
        self.frame = QFrame(self.centralwidget)
        self.frame.setObjectName(u"frame")
        self.frame.setGeometry(QRect(50, 50, 400, 580))
        self.frame.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 2px solid #8B5A2B;\n"
"    border-radius: 18px;\n"
"}")
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.logo = QLabel(self.frame)
        self.logo.setObjectName(u"logo")
        self.logo.setGeometry(QRect(80, 30, 240, 140))
        self.logo.setStyleSheet(u"border: none;\n"
"background: transparent;")
        self.logo.setPixmap(QPixmap(u"../\ub2e4\uc6b4\ub85c\ub4dc/logo.png"))
        self.logo.setScaledContents(True)
        self.logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.id = QLineEdit(self.frame)
        self.id.setObjectName(u"id")
        self.id.setGeometry(QRect(50, 220, 300, 42))
        self.id.setStyleSheet(u"QLineEdit {\n"
"    background-color: #FFFFFF;\n"
"    border: 1px solid #B08A63;\n"
"    border-radius: 8px;\n"
"    padding-left: 12px;\n"
"    font-size: 14px;\n"
"    color: #3B2415;\n"
"}\n"
"\n"
"QLineEdit:focus {\n"
"    border: 2px solid #7A4A24;\n"
"}")
        self.password = QLineEdit(self.frame)
        self.password.setObjectName(u"password")
        self.password.setGeometry(QRect(50, 280, 300, 42))
        self.password.setStyleSheet(u"QLineEdit {\n"
"    background-color: #FFFFFF;\n"
"    border: 1px solid #B08A63;\n"
"    border-radius: 8px;\n"
"    padding-left: 12px;\n"
"    font-size: 14px;\n"
"    color: #3B2415;\n"
"}\n"
"\n"
"QLineEdit:focus {\n"
"    border: 2px solid #7A4A24;\n"
"}")
        self.id_save = QCheckBox(self.frame)
        self.id_save.setObjectName(u"id_save")
        self.id_save.setGeometry(QRect(50, 345, 300, 30))
        self.login_2 = QPushButton(self.frame)
        self.login_2.setObjectName(u"login_2")
        self.login_2.setGeometry(QRect(50, 395, 300, 42))
        self.login_2.setStyleSheet(u"QPushButton {\n"
"    background-color: #6B3F1D;\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    font-size: 15px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #7D4B24;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #4A2A12;\n"
"}")
        self.exid = QPushButton(self.frame)
        self.exid.setObjectName(u"exid")
        self.exid.setGeometry(QRect(50, 470, 300, 42))
        self.exid.setStyleSheet(u"QPushButton {\n"
"    background-color: #F7F1E8;\n"
"    color: #4A2A12;\n"
"    border: 1px solid #B08A63;\n"
"    border-radius: 8px;\n"
"    font-size: 14px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #E8D8C3;\n"
"}")
        self.label = QLabel(self.frame)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(70, 30, 260, 180))
        self.label.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    background: transparent;\n"
"}")
        self.label.setPixmap(QPixmap(u"../../\ub2e4\uc6b4\ub85c\ub4dc/logo.png"))
        self.label.setScaledContents(True)
        self.id.raise_()
        self.password.raise_()
        self.id_save.raise_()
        self.login_2.raise_()
        self.exid.raise_()
        self.logo.raise_()
        self.label.raise_()
        login.setCentralWidget(self.centralwidget)

        self.retranslateUi(login)

        QMetaObject.connectSlotsByName(login)
    # setupUi

    def retranslateUi(self, login):
        login.setWindowTitle(QCoreApplication.translate("login", u"login", None))
        self.logo.setText("")
        self.id.setText(QCoreApplication.translate("login", u"\U0001f464 \U0000c544\U0000c774\U0000b514\U0000b97c \U0000c785\U0000b825\U0000d558\U0000c138\U0000c694", None))
        self.password.setText(QCoreApplication.translate("login", u"\U0001f512 \U0000be44\U0000bc00\U0000bc88\U0000d638\U0000b97c \U0000c785\U0000b825\U0000d558\U0000c138\U0000c694", None))
        self.id_save.setText(QCoreApplication.translate("login", u"\uc544\uc774\ub514 \uc800\uc7a5\ud558\uae30", None))
        self.login_2.setText(QCoreApplication.translate("login", u"\ub85c\uadf8\uc778", None))
        self.exid.setText(QCoreApplication.translate("login", u"\uc885\ub8cc", None))
        self.label.setText("")
    # retranslateUi


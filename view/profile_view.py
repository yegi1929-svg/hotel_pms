# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QFrame, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QWidget)

class Ui_profile(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(500, 420)
        Dialog.setStyleSheet(u"QDialog {\n"
"    background-color: #F8F4EE;\n"
"}")
        self.main_frame = QFrame(Dialog)
        self.main_frame.setObjectName(u"main_frame")
        self.main_frame.setGeometry(QRect(20, 20, 460, 380))
        self.main_frame.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 15px;\n"
"}")
        self.main_frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.main_frame.setFrameShadow(QFrame.Shadow.Raised)
        self.label = QLabel(self.main_frame)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(180, 25, 120, 40))
        self.label.setStyleSheet(u"QLabel {\n"
"    color: #6B3F1D;\n"
"    font-size: 18pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_2 = QLabel(self.main_frame)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(60, 100, 100, 30))
        self.label_2.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.label_2.setStyleSheet(u"QLabel {\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}")
        self.label_2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lineEdit = QLineEdit(self.main_frame)
        self.lineEdit.setObjectName(u"lineEdit")
        self.lineEdit.setGeometry(QRect(170, 95, 230, 38))
        self.lineEdit.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 10pt;\n"
"    color: #3B2415;\n"
"}\n"
"\n"
"QLineEdit:focus {\n"
"    border: 2px solid #8B5A2B;\n"
"}")
        self.label_3 = QLabel(self.main_frame)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(60, 155, 100, 30))
        self.label_3.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.label_3.setStyleSheet(u"QLabel {\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}")
        self.label_3.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lineEdit_2 = QLineEdit(self.main_frame)
        self.lineEdit_2.setObjectName(u"lineEdit_2")
        self.lineEdit_2.setGeometry(QRect(170, 150, 230, 38))
        self.lineEdit_2.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 10pt;\n"
"    color: #3B2415;\n"
"}\n"
"\n"
"QLineEdit:focus {\n"
"    border: 2px solid #8B5A2B;\n"
"}")
        self.label_4 = QLabel(self.main_frame)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(60, 210, 100, 30))
        self.label_4.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.label_4.setStyleSheet(u"QLabel {\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}")
        self.label_4.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lineEdit_3 = QLineEdit(self.main_frame)
        self.lineEdit_3.setObjectName(u"lineEdit_3")
        self.lineEdit_3.setGeometry(QRect(170, 205, 230, 38))
        self.lineEdit_3.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 10pt;\n"
"    color: #3B2415;\n"
"}\n"
"\n"
"QLineEdit:focus {\n"
"    border: 2px solid #8B5A2B;\n"
"}")
        self.pushButton = QPushButton(self.main_frame)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setGeometry(QRect(105, 300, 130, 45))
        self.pushButton.setStyleSheet(u"QPushButton {\n"
"    background-color: #8B5A2B;\n"
"    color: white;\n"
"    border: none;\n"
"    border-radius: 8px;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #6B3F1D;\n"
"}")
        self.pushButton_2 = QPushButton(self.main_frame)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setGeometry(QRect(260, 300, 130, 45))
        self.pushButton_2.setStyleSheet(u"QPushButton {\n"
"    background-color: #2C3E50;\n"
"    color: white;\n"
"    border: none;\n"
"    border-radius: 8px;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #34495E;\n"
"}")

        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.label.setText(QCoreApplication.translate("Dialog", u"\uace0\uac1d \ub4f1\ub85d", None))
        self.label_2.setText(QCoreApplication.translate("Dialog", u"\uace0\uac1d\uba85", None))
        self.label_3.setText(QCoreApplication.translate("Dialog", u"\uc5f0\ub77d\ucc98", None))
        self.label_4.setText(QCoreApplication.translate("Dialog", u"\uc774\uba54\uc77c", None))
        self.pushButton.setText(QCoreApplication.translate("Dialog", u"\ub4f1\ub85d", None))
        self.pushButton_2.setText(QCoreApplication.translate("Dialog", u"\uc0ad\uc81c", None))
    # retranslateUi


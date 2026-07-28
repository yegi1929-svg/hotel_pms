# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'addroom.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDialog, QFrame,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QWidget)

class Ui_addroom(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(520, 560)
        Dialog.setStyleSheet(u"QDialog {\n"
"    background-color: #F8F4EE;\n"
"}")
        self.frame_room_register = QFrame(Dialog)
        self.frame_room_register.setObjectName(u"frame_room_register")
        self.frame_room_register.setGeometry(QRect(20, 20, 480, 520))
        self.frame_room_register.setStyleSheet(u"#frame_room_register {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 15px;\n"
"}")
        self.frame_room_register.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_room_register.setFrameShadow(QFrame.Shadow.Raised)
        self.label = QLabel(self.frame_room_register)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(180, 25, 140, 40))
        self.label.setStyleSheet(u"QLabel {\n"
"    color: #6B3F1D;\n"
"    font-size: 18pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"    background: transparent;\n"
"}")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_2 = QLabel(self.frame_room_register)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(60, 100, 100, 30))
        self.label_2.setStyleSheet(u"QLabel {\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"    background: transparent;\n"
"}")
        self.lineEdit = QLineEdit(self.frame_room_register)
        self.lineEdit.setObjectName(u"lineEdit")
        self.lineEdit.setGeometry(QRect(180, 95, 220, 38))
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
        self.label_3 = QLabel(self.frame_room_register)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(60, 155, 100, 30))
        self.label_3.setStyleSheet(u"QLabel {\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"    background: transparent;\n"
"}")
        self.lineEdit_2 = QLineEdit(self.frame_room_register)
        self.lineEdit_2.setObjectName(u"lineEdit_2")
        self.lineEdit_2.setGeometry(QRect(180, 205, 220, 38))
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
        self.label_4 = QLabel(self.frame_room_register)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(60, 210, 100, 30))
        self.label_4.setStyleSheet(u"QLabel {\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"    background: transparent;\n"
"}")
        self.comboBox = QComboBox(self.frame_room_register)
        self.comboBox.setObjectName(u"comboBox")
        self.comboBox.setGeometry(QRect(180, 150, 220, 38))
        self.comboBox.setStyleSheet(u"background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 8px;\n"
"    font-size: 10pt;\n"
"    color: #3B2415;\n")
        self.label_5 = QLabel(self.frame_room_register)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(60, 265, 100, 30))
        self.label_5.setStyleSheet(u"QLabel {\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"    background: transparent;\n"
"}")
        self.lineEdit_3 = QLineEdit(self.frame_room_register)
        self.lineEdit_3.setObjectName(u"lineEdit_3")
        self.lineEdit_3.setGeometry(QRect(180, 260, 220, 38))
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
        self.pushButton = QPushButton(self.frame_room_register)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setGeometry(QRect(180, 435, 140, 45))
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

        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.label.setText(QCoreApplication.translate("Dialog", u"\uac1d\uc2e4 \ub4f1\ub85d", None))
        self.label_2.setText(QCoreApplication.translate("Dialog", u"\uac1d\uc2e4\ubc88\ud638", None))
        self.label_3.setText(QCoreApplication.translate("Dialog", u"\uac1d\uc2e4\ud0c0\uc785", None))
        self.label_4.setText(QCoreApplication.translate("Dialog", u"\uce68\ub300 \uad6c\uc131", None))
        self.label_5.setText(QCoreApplication.translate("Dialog", u"\ucd5c\uace0 \uac1d\ub2e8\uac00", None))
        self.pushButton.setText(QCoreApplication.translate("Dialog", u"\ub4f1\ub85d", None))
    # retranslateUi


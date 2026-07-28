# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 're.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QDialog,
    QFrame, QHeaderView, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QTableView, QTextEdit,
    QWidget)

class Ui_booking(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(760, 760)
        Dialog.setStyleSheet(u"QDialog {\n"
"    background-color: #F8F4EE;\n"
"}")
        self.frame_reservation_popup = QFrame(Dialog)
        self.frame_reservation_popup.setObjectName(u"frame_reservation_popup")
        self.frame_reservation_popup.setGeometry(QRect(20, 20, 720, 720))
        self.frame_reservation_popup.setStyleSheet(u"#frame_reservation_popup {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 15px;\n"
"}")
        self.frame_reservation_popup.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_reservation_popup.setFrameShadow(QFrame.Shadow.Raised)
        self.frame_customer_lookup = QFrame(self.frame_reservation_popup)
        self.frame_customer_lookup.setObjectName(u"frame_customer_lookup")
        self.frame_customer_lookup.setGeometry(QRect(30, 80, 330, 300))
        self.frame_customer_lookup.setStyleSheet(u"#frame_customer_lookup {\n"
"    background-color: #FFFFFF;\n"
"    border: 1px solid #D8C3A5;\n"
"    border-radius: 12px;\n"
"}")
        self.frame_customer_lookup.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_customer_lookup.setFrameShadow(QFrame.Shadow.Raised)
        self.label_2 = QLabel(self.frame_customer_lookup)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(20, 15, 150, 30))
        self.label_2.setStyleSheet(u"QLabel {\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"    background: transparent;\n"
"}")
        self.pushButton_3 = QPushButton(self.frame_customer_lookup)
        self.pushButton_3.setObjectName(u"pushButton_3")
        self.pushButton_3.setGeometry(QRect(245, 62, 60, 30))
        self.pushButton_3.setStyleSheet(u"QPushButton {\n"
"    background-color: #FFFFFF;\n"
"    color: #8B5A2B;\n"
"    border: 1px solid #8B5A2B;\n"
"    border-radius: 8px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #F3E6D8;\n"
"}")
        self.label_3 = QLabel(self.frame_customer_lookup)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(20, 115, 80, 30))
        self.label_3.setStyleSheet(u"QLabel {\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}")
        self.lineEdit_2 = QLineEdit(self.frame_customer_lookup)
        self.lineEdit_2.setObjectName(u"lineEdit_2")
        self.lineEdit_2.setGeometry(QRect(105, 62, 130, 35))
        self.lineEdit_2.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 10pt;\n"
"    color: #3B2415;\n"
"}\n"
"\n"
"QLineEdit[readOnly=\"true\"] {\n"
"    background-color: #F5F3EF;\n"
"    color: #666666;\n"
"}")
        self.label_4 = QLabel(self.frame_customer_lookup)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(20, 165, 80, 30))
        self.label_4.setStyleSheet(u"QLabel {\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}")
        self.lineEdit_3 = QLineEdit(self.frame_customer_lookup)
        self.lineEdit_3.setObjectName(u"lineEdit_3")
        self.lineEdit_3.setGeometry(QRect(105, 112, 200, 35))
        self.lineEdit_3.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 10pt;\n"
"    color: #3B2415;\n"
"}\n"
"\n"
"QLineEdit[readOnly=\"true\"] {\n"
"    background-color: #F5F3EF;\n"
"    color: #666666;\n"
"}")
        self.label_8 = QLabel(self.frame_customer_lookup)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setGeometry(QRect(20, 65, 80, 30))
        self.label_8.setStyleSheet(u"QLabel {\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}")
        self.lineEdit_4 = QLineEdit(self.frame_customer_lookup)
        self.lineEdit_4.setObjectName(u"lineEdit_4")
        self.lineEdit_4.setGeometry(QRect(105, 162, 200, 35))
        self.lineEdit_4.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 10pt;\n"
"    color: #3B2415;\n"
"}\n"
"\n"
"QLineEdit[readOnly=\"true\"] {\n"
"    background-color: #F5F3EF;\n"
"    color: #666666;\n"
"}")
        self.label_5 = QLabel(self.frame_customer_lookup)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(20, 215, 80, 30))
        self.label_5.setStyleSheet(u"QLabel {\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}")
        self.lineEdit_5 = QLineEdit(self.frame_customer_lookup)
        self.lineEdit_5.setObjectName(u"lineEdit_5")
        self.lineEdit_5.setGeometry(QRect(105, 212, 200, 35))
        self.lineEdit_5.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 10pt;\n"
"    color: #3B2415;\n"
"}\n"
"\n"
"QLineEdit[readOnly=\"true\"] {\n"
"    background-color: #F5F3EF;\n"
"    color: #666666;\n"
"}")
        self.frame_reservation_input = QFrame(self.frame_reservation_popup)
        self.frame_reservation_input.setObjectName(u"frame_reservation_input")
        self.frame_reservation_input.setGeometry(QRect(380, 80, 310, 300))
        self.frame_reservation_input.setStyleSheet(u"#frame_reservation_input {\n"
"    background-color: #FFFFFF;\n"
"    border: 1px solid #D8C3A5;\n"
"    border-radius: 12px;\n"
"}\n"
"")
        self.frame_reservation_input.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_reservation_input.setFrameShadow(QFrame.Shadow.Raised)
        self.label_6 = QLabel(self.frame_reservation_input)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setGeometry(QRect(20, 65, 80, 30))
        self.label_6.setStyleSheet(u"QLabel {\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}")
        self.comboBox = QComboBox(self.frame_reservation_input)
        self.comboBox.setObjectName(u"comboBox")
        self.comboBox.setGeometry(QRect(115, 62, 160, 35))
        self.comboBox.setStyleSheet(u"background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    font-size: 10pt;\n"
"    color: #3B2415;\n"
)
        self.label_7 = QLabel(self.frame_reservation_input)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setGeometry(QRect(320, 25, 80, 30))
        self.label_7.setStyleSheet(u"QLabel {\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}")
        self.comboBox_2 = QComboBox(self.frame_reservation_input)
        self.comboBox_2.setObjectName(u"comboBox_2")
        self.comboBox_2.setGeometry(QRect(400, 22, 160, 35))
        self.label_9 = QLabel(self.frame_reservation_input)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setGeometry(QRect(20, 15, 150, 30))
        self.label_9.setStyleSheet(u"QLabel {\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"    background: transparent;\n"
"}")
        self.label_10 = QLabel(self.frame_reservation_input)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setGeometry(QRect(20, 115, 80, 30))
        self.label_10.setStyleSheet(u"QLabel {\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}")
        self.dateEdit = QDateEdit(self.frame_reservation_input)
        self.dateEdit.setObjectName(u"dateEdit")
        self.dateEdit.setGeometry(QRect(115, 112, 160, 35))
        self.dateEdit.setStyleSheet(u"background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 8px;\n"
"    font-size: 10pt;\n"
"    color: #3B2415;\n"
"")
        self.label_11 = QLabel(self.frame_reservation_input)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setGeometry(QRect(20, 165, 80, 30))
        self.label_11.setStyleSheet(u"QLabel {\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}")
        self.dateEdit_2 = QDateEdit(self.frame_reservation_input)
        self.dateEdit_2.setObjectName(u"dateEdit_2")
        self.dateEdit_2.setGeometry(QRect(115, 162, 160, 35))
        self.dateEdit_2.setStyleSheet(u"background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 8px;\n"
"    font-size: 10pt;\n"
"    color: #3B2415;\n"
"")
        self.label_12 = QLabel(self.frame_reservation_input)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setGeometry(QRect(20, 165, 80, 30))
        self.label_12.setStyleSheet(u"QLabel {\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}")
        self.label_13 = QLabel(self.frame_reservation_input)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setGeometry(QRect(20, 215, 80, 30))
        self.label_13.setStyleSheet(u"QLabel {\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}")
        self.lineEdit_6 = QLineEdit(self.frame_reservation_input)
        self.lineEdit_6.setObjectName(u"lineEdit_6")
        self.lineEdit_6.setGeometry(QRect(115, 212, 160, 35))
        self.lineEdit_6.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 10pt;\n"
"    color: #3B2415;\n"
"}\n"
"\n"
"QLineEdit[readOnly=\"true\"] {\n"
"    background-color: #F5F3EF;\n"
"    color: #666666;\n"
"}")
        self.frame_internal_memo = QFrame(self.frame_reservation_popup)
        self.frame_internal_memo.setObjectName(u"frame_internal_memo")
        self.frame_internal_memo.setGeometry(QRect(30, 565, 660, 80))
        self.frame_internal_memo.setStyleSheet(u"#frame_internal_memo {\n"
"    background-color: #FFFFFF;\n"
"    border: 1px solid #D8C3A5;\n"
"    border-radius: 12px;\n"
"}")
        self.frame_internal_memo.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_internal_memo.setFrameShadow(QFrame.Shadow.Raised)
        self.label_21 = QLabel(self.frame_internal_memo)
        self.label_21.setObjectName(u"label_21")
        self.label_21.setGeometry(QRect(20, 20, 100, 30))
        self.label_21.setStyleSheet(u"QLabel {\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"    background: transparent;\n"
"}")
        self.textEdit = QTextEdit(self.frame_internal_memo)
        self.textEdit.setObjectName(u"textEdit")
        self.textEdit.setGeometry(QRect(130, 10, 510, 50))
        self.textEdit.setStyleSheet(u"QTextEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding: 5px;\n"
"}")
        self.label = QLabel(self.frame_reservation_popup)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(305, 20, 140, 40))
        self.label.setStyleSheet(u"QLabel {\n"
"    color: #6B3F1D;\n"
"    font-size: 18pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"    background: transparent;\n"
"}")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.frame_reservation_memo_2 = QFrame(self.frame_reservation_popup)
        self.frame_reservation_memo_2.setObjectName(u"frame_reservation_memo_2")
        self.frame_reservation_memo_2.setGeometry(QRect(30, 395, 660, 150))
        self.frame_reservation_memo_2.setStyleSheet(u"QFrame {\n"
"    background-color: white;\n"
"    border: 1px solid #D8C3A5;\n"
"    border-radius: 12px;\n"
"}")
        self.frame_reservation_memo_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_reservation_memo_2.setFrameShadow(QFrame.Shadow.Raised)
        self.label_14 = QLabel(self.frame_reservation_memo_2)
        self.label_14.setObjectName(u"label_14")
        self.label_14.setGeometry(QRect(20, 10, 160, 30))
        self.label_14.setStyleSheet(u"QLabel {\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"    background: transparent;\n"
"}")
        self.tableView = QTableView(self.frame_reservation_memo_2)
        self.tableView.setObjectName(u"tableView")
        self.tableView.setGeometry(QRect(20, 40, 620, 95))
        self.tableView.setStyleSheet(u"QTableWidget {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    gridline-color: #E5D3BF;\n"
"    selection-background-color: #D7B899;\n"
"    selection-color: black;\n"
"    font-size: 10pt;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color: #8B5A2B;\n"
"    color: white;\n"
"    padding: 5px;\n"
"    border: none;\n"
"    font-weight: bold;\n"
"}")
        self.pushButton = QPushButton(self.frame_reservation_popup)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setGeometry(QRect(300, 665, 140, 42))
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
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #4A2A12;\n"
"}")

        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.label_2.setText(QCoreApplication.translate("Dialog", u"\uace0\uac1d \uc815\ubcf4", None))
        self.pushButton_3.setText(QCoreApplication.translate("Dialog", u"\uace0\uac1d\uc870\ud68c", None))
        self.label_3.setText(QCoreApplication.translate("Dialog", u"\uc131\ud568", None))
        self.label_4.setText(QCoreApplication.translate("Dialog", u"\uc5f0\ub77d\ucc98", None))
        self.label_8.setText(QCoreApplication.translate("Dialog", u"\uace0\uac1d\ubc88\ud638", None))
        self.label_5.setText(QCoreApplication.translate("Dialog", u"\uc774\uba54\uc77c", None))
        self.label_6.setText(QCoreApplication.translate("Dialog", u"\uac1d\uc2e4\ud0c0\uc785", None))
        self.label_7.setText(QCoreApplication.translate("Dialog", u"\uccb4\ud06c\uc778", None))
        self.label_9.setText(QCoreApplication.translate("Dialog", u"\uc608\uc57d \uc815\ubcf4", None))
        self.label_10.setText(QCoreApplication.translate("Dialog", u"\uccb4\ud06c\uc778", None))
        self.label_11.setText(QCoreApplication.translate("Dialog", u"\uccb4\ud06c\uc544\uc6c3", None))
        self.label_12.setText(QCoreApplication.translate("Dialog", u"\uccb4\ud06c\uc544\uc6c3", None))
        self.label_13.setText(QCoreApplication.translate("Dialog", u"\uc219\ubc15\uc77c\uc218", None))
        self.label_21.setText(QCoreApplication.translate("Dialog", u"Memo", None))
        self.label.setText(QCoreApplication.translate("Dialog", u"\uc608\uc57d \ub4f1\ub85d", None))
        self.label_14.setText(QCoreApplication.translate("Dialog", u"\uc77c\uc790\ubcc4 RATE \uc785\ub825", None))
        self.pushButton.setText(QCoreApplication.translate("Dialog", u"\ub4f1\ub85d", None))
    # retranslateUi


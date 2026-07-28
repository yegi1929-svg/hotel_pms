# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QFrame,
    QHeaderView, QLabel, QLineEdit, QMainWindow,
    QPushButton, QSizePolicy, QTabWidget, QTableWidget,
    QTableWidgetItem, QTextEdit, QWidget)

class ui_main(object):
# 위젯 이름 정리 기준
    # - frame_ : 화면 구역
    # - lbl_   : QLabel 제목 / 표시값
    # - edit_  : QLineEdit 입력칸
    # - btn_   : QPushButton 버튼
    # - table_ : QTableWidget 테이블
    # - combo_ : QComboBox 선택박스
    # - date_  : QDateEdit 날짜 입력
    # - text_  : QTextEdit 메모 입력

    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1400, 900)
        self.central_widget = QWidget(MainWindow)
        self.central_widget.setObjectName(u"central_widget")
        self.tab_main_container = QTabWidget(self.central_widget)
        self.tab_main_container.setObjectName(u"tab_main_container")
        self.tab_main_container.setGeometry(QRect(20, 20, 1360, 840))
        self.tab_main_container.setStyleSheet(u"QTabWidget::pane {\n"
"    border: 2px solid #8B5A2B;\n"
"    border-radius: 10px;\n"
"    background-color: #FFFDF8;\n"
"    top: -1px;\n"
"}\n"
"\n"
"QTabBar::tab {\n"
"    background-color: #F7F1E8;\n"
"    color: #3B2415;\n"
"    border: 1px solid #B08A63;\n"
"    border-bottom: none;\n"
"    border-top-left-radius: 8px;\n"
"    border-top-right-radius: 8px;\n"
"    padding: 10px 24px;\n"
"    min-width: 130px;\n"
"    font-size: 14px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QTabBar::tab:selected {\n"
"    background-color: #6B3F1D;\n"
"    color: white;\n"
"}\n"
"\n"
"QTabBar::tab:hover {\n"
"    background-color: #E8D8C3;\n"
"}")
        # 메인 대시보드 탭
        self.tab_main = QWidget()
        self.tab_main.setObjectName(u"tab_main")
        self.frame_today_status = QFrame(self.tab_main)
        self.frame_today_status.setObjectName(u"frame_today_status")
        self.frame_today_status.setGeometry(QRect(20, 20, 620, 500))
        self.frame_today_status.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 15px;\n"
"}")
        self.frame_today_status.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_today_status.setFrameShadow(QFrame.Shadow.Raised)
        self.lbl_today_status_title = QLabel(self.frame_today_status)
        self.lbl_today_status_title.setObjectName(u"lbl_today_status_title")
        self.lbl_today_status_title.setGeometry(QRect(20, 20, 180, 40))
        self.lbl_today_status_title.setStyleSheet(u"background-color: #8B5A2B;\n"
"color: white;\n"
"border-radius: 10px;\n"
"padding-left: 10px;\n"
"font-size: 14pt;\n"
"font-weight: bold;")
        self.lbl_today_status_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_available_rooms_box = QLabel(self.frame_today_status)
        self.lbl_available_rooms_box.setObjectName(u"lbl_available_rooms_box")
        self.lbl_available_rooms_box.setGeometry(QRect(20, 80, 250, 160))
        font = QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.lbl_available_rooms_box.setFont(font)
        self.lbl_available_rooms_box.setStyleSheet(u"QFrame {\n"
"    background-color: white;\n"
"    border: 1px solid #D7B899;\n"
"    border-radius: 12px;\n"
"}")
        self.lbl_available_rooms_box.setAlignment(Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)
        self.lbl_checkin_box = QLabel(self.frame_today_status)
        self.lbl_checkin_box.setObjectName(u"lbl_checkin_box")
        self.lbl_checkin_box.setGeometry(QRect(320, 80, 250, 160))
        self.lbl_checkin_box.setFont(font)
        self.lbl_checkin_box.setStyleSheet(u"QFrame {\n"
"    background-color: white;\n"
"    border: 1px solid #D7B899;\n"
"    border-radius: 12px;\n"
"}")
        self.lbl_checkin_box.setAlignment(Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)
        self.lbl_checkout_box = QLabel(self.frame_today_status)
        self.lbl_checkout_box.setObjectName(u"lbl_checkout_box")
        self.lbl_checkout_box.setGeometry(QRect(320, 280, 250, 160))
        self.lbl_checkout_box.setFont(font)
        self.lbl_checkout_box.setStyleSheet(u"QFrame {\n"
"    background-color: white;\n"
"    border: 1px solid #D7B899;\n"
"    border-radius: 12px;\n"
"}")
        self.lbl_checkout_box.setAlignment(Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)
        self.lbl_upgrade_box = QLabel(self.frame_today_status)
        self.lbl_upgrade_box.setObjectName(u"lbl_upgrade_box")
        self.lbl_upgrade_box.setGeometry(QRect(20, 280, 250, 160))
        self.lbl_upgrade_box.setFont(font)
        self.lbl_upgrade_box.setStyleSheet(u"QFrame {\n"
"    background-color: white;\n"
"    border: 1px solid #D7B899;\n"
"    border-radius: 12px;\n"
"}")
        self.lbl_upgrade_box.setAlignment(Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)
        self.lbl_available_room_count = QLabel(self.frame_today_status)
        self.lbl_available_room_count.setObjectName(u"lbl_available_room_count")
        self.lbl_available_room_count.setGeometry(QRect(105, 150, 80, 40))
        self.lbl_available_room_count.setStyleSheet(u"color: #8B5A2B;;")
        self.lbl_available_room_count.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_checkin_count = QLabel(self.frame_today_status)
        self.lbl_checkin_count.setObjectName(u"lbl_checkin_count")
        self.lbl_checkin_count.setGeometry(QRect(405, 150, 80, 40))
        self.lbl_checkin_count.setStyleSheet(u"color: #2E86DE;")
        self.lbl_checkin_count.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_upgrade_count = QLabel(self.frame_today_status)
        self.lbl_upgrade_count.setObjectName(u"lbl_upgrade_count")
        self.lbl_upgrade_count.setGeometry(QRect(105, 350, 80, 40))
        self.lbl_upgrade_count.setStyleSheet(u"color: #D4A017;")
        self.lbl_upgrade_count.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_checkout_count = QLabel(self.frame_today_status)
        self.lbl_checkout_count.setObjectName(u"lbl_checkout_count")
        self.lbl_checkout_count.setGeometry(QRect(405, 350, 80, 40))
        self.lbl_checkout_count.setStyleSheet(u"color: #E67E22;")
        self.lbl_checkout_count.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.frame_room_status = QFrame(self.tab_main)
        self.frame_room_status.setObjectName(u"frame_room_status")
        self.frame_room_status.setGeometry(QRect(660, 20, 680, 500))
        self.frame_room_status.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 15px;\n"
"}")
        self.frame_room_status.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_room_status.setFrameShadow(QFrame.Shadow.Raised)
        self.lbl_room_status_title = QLabel(self.frame_room_status)
        self.lbl_room_status_title.setObjectName(u"lbl_room_status_title")
        self.lbl_room_status_title.setGeometry(QRect(20, 15, 180, 40))
        self.lbl_room_status_title.setStyleSheet(u"background-color: #8B5A2B;\n"
"color: white;\n"
"border-radius: 10px;\n"
"padding-left: 10px;\n"
"font-size: 14pt;\n"
"font-weight: bold;")
        self.lbl_room_status_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_total_rooms_box = QLabel(self.frame_room_status)
        self.lbl_total_rooms_box.setObjectName(u"lbl_total_rooms_box")
        self.lbl_total_rooms_box.setGeometry(QRect(360, 290, 290, 90))
        self.lbl_total_rooms_box.setStyleSheet(u"QFrame {\n"
"    background-color: white;\n"
"    border: 1px solid #D8C3A5;\n"
"    border-radius: 12px;\n"
"}")
        self.lbl_out_of_order_box = QLabel(self.frame_room_status)
        self.lbl_out_of_order_box.setObjectName(u"lbl_out_of_order_box")
        self.lbl_out_of_order_box.setGeometry(QRect(30, 70, 620, 90))
        self.lbl_out_of_order_box.setStyleSheet(u"QFrame {\n"
"    background-color: white;\n"
"    border: 1px solid #D8C3A5;\n"
"    border-radius: 12px;\n"
"}")
        self.lbl_vacant_clean_box = QLabel(self.frame_room_status)
        self.lbl_vacant_clean_box.setObjectName(u"lbl_vacant_clean_box")
        self.lbl_vacant_clean_box.setGeometry(QRect(30, 180, 290, 90))
        self.lbl_vacant_clean_box.setStyleSheet(u"QFrame {\n"
"    background-color: white;\n"
"    border: 1px solid #D8C3A5;\n"
"    border-radius: 12px;\n"
"}")
        self.lbl_vacant_dirty_box = QLabel(self.frame_room_status)
        self.lbl_vacant_dirty_box.setObjectName(u"lbl_vacant_dirty_box")
        self.lbl_vacant_dirty_box.setGeometry(QRect(360, 180, 290, 90))
        self.lbl_vacant_dirty_box.setStyleSheet(u"QFrame {\n"
"    background-color: white;\n"
"    border: 1px solid #D8C3A5;\n"
"    border-radius: 12px;\n"
"}")
        self.lbl_occupied_clean_box = QLabel(self.frame_room_status)
        self.lbl_occupied_clean_box.setObjectName(u"lbl_occupied_clean_box")
        self.lbl_occupied_clean_box.setGeometry(QRect(30, 290, 290, 90))
        self.lbl_occupied_clean_box.setStyleSheet(u"QFrame {\n"
"    background-color: white;\n"
"    border: 1px solid #D8C3A5;\n"
"    border-radius: 12px;\n"
"}")
        self.lbl_out_of_order_count = QLabel(self.frame_room_status)
        self.lbl_out_of_order_count.setObjectName(u"lbl_out_of_order_count")
        self.lbl_out_of_order_count.setGeometry(QRect(520, 100, 100, 40))
        self.lbl_out_of_order_count.setStyleSheet(u"color: #D63031;")
        self.lbl_out_of_order_count.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_vacant_dirty_count = QLabel(self.frame_room_status)
        self.lbl_vacant_dirty_count.setObjectName(u"lbl_vacant_dirty_count")
        self.lbl_vacant_dirty_count.setGeometry(QRect(530, 205, 90, 40))
        self.lbl_vacant_dirty_count.setStyleSheet(u"color: #F39C12;")
        self.lbl_vacant_dirty_count.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_total_rooms_count = QLabel(self.frame_room_status)
        self.lbl_total_rooms_count.setObjectName(u"lbl_total_rooms_count")
        self.lbl_total_rooms_count.setGeometry(QRect(530, 315, 90, 40))
        self.lbl_total_rooms_count.setStyleSheet(u"color: #6B3F1D;")
        self.lbl_total_rooms_count.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_vacant_clean_count = QLabel(self.frame_room_status)
        self.lbl_vacant_clean_count.setObjectName(u"lbl_vacant_clean_count")
        self.lbl_vacant_clean_count.setGeometry(QRect(210, 205, 90, 40))
        self.lbl_vacant_clean_count.setStyleSheet(u"color: #27AE60;")
        self.lbl_vacant_clean_count.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_occupied_clean_count = QLabel(self.frame_room_status)
        self.lbl_occupied_clean_count.setObjectName(u"lbl_occupied_clean_count")
        self.lbl_occupied_clean_count.setGeometry(QRect(210, 315, 90, 40))
        self.lbl_occupied_clean_count.setStyleSheet(u"color: #2980B9;")
        self.lbl_occupied_clean_count.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.tab_main_container.addTab(self.tab_main, "")
        # 고객 관리 탭
        self.tab_guest = QWidget()
        self.tab_guest.setObjectName(u"tab_guest")
        self.frame_customer_search = QFrame(self.tab_guest)
        self.frame_customer_search.setObjectName(u"frame_customer_search")
        self.frame_customer_search.setGeometry(QRect(20, 20, 1320, 70))
        self.frame_customer_search.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 10px;\n"
"}")
        self.frame_customer_search.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_customer_search.setFrameShadow(QFrame.Shadow.Raised)
        self.edit_customer_search = QLineEdit(self.frame_customer_search)
        self.edit_customer_search.setObjectName(u"edit_customer_search")
        self.edit_customer_search.setGeometry(QRect(20, 15, 500, 40))
        self.edit_customer_search.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 12pt;\n"
"    color: #3B2415;\n"
"}\n"
"\n"
"QLineEdit:focus {\n"
"    border: 2px solid #8B5A2B;\n"
"}")
        self.btn_customer_search = QPushButton(self.frame_customer_search)
        self.btn_customer_search.setObjectName(u"btn_customer_search")
        self.btn_customer_search.setGeometry(QRect(570, 15, 100, 40))
        self.btn_customer_search.setStyleSheet(u"QPushButton {\n"
"    background-color: #FFFFFF;\n"
"    border: 1px solid #8B5A2B;\n"
"    border-radius: 8px;\n"
"    color: #8B5A2B;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #F3E6D8;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #E4D2BF;\n"
"}")
        self.btn_customer_refresh = QPushButton(self.frame_customer_search)
        self.btn_customer_refresh.setObjectName(u"btn_customer_refresh")
        self.btn_customer_refresh.setGeometry(QRect(730, 15, 100, 40))
        self.btn_customer_refresh.setStyleSheet(u"QPushButton {\n"
"    background-color: #FFFFFF;\n"
"    border: 1px solid #8B5A2B;\n"
"    border-radius: 8px;\n"
"    color: #8B5A2B;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #F3E6D8;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #E4D2BF;\n"
"}")
        self.btn_guest_refresh_2 = QPushButton(self.frame_customer_search)
        self.btn_guest_refresh_2.setObjectName(u"btn_guest_refresh_2")
        self.btn_guest_refresh_2.setGeometry(QRect(890, 15, 100, 40))
        self.btn_guest_refresh_2.setStyleSheet(u"QPushButton {\n"
"    background-color: #8B5A2B;\n"
"    border: none;\n"
"    border-radius: 8px;\n"
"    color: white;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #6B3F1D;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #5A3218;\n"
"}")
        self.frame_customer_list = QFrame(self.tab_guest)
        self.frame_customer_list.setObjectName(u"frame_customer_list")
        self.frame_customer_list.setGeometry(QRect(20, 110, 1320, 380))
        self.frame_customer_list.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 10px;\n"
"}")
        self.frame_customer_list.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_customer_list.setFrameShadow(QFrame.Shadow.Raised)
        self.table_customer_list = QTableWidget(self.frame_customer_list)
        self.table_customer_list.setObjectName(u"table_customer_list")
        self.table_customer_list.setGeometry(QRect(10, 10, 1300, 360))
        self.table_customer_list.setStyleSheet(u"QTableWidget {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 10px;\n"
"    gridline-color: #E5D3BF;\n"
"    selection-background-color: #D7B899;\n"
"    selection-color: black;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color: #8B5A2B;\n"
"    color: white;\n"
"    padding: 5px;\n"
"    border: none;\n"
"    font-weight: bold;\n"
"}")
        self.frame_customer_detail = QFrame(self.tab_guest)
        self.frame_customer_detail.setObjectName(u"frame_customer_detail")
        self.frame_customer_detail.setGeometry(QRect(20, 500, 1320, 280))
        self.frame_customer_detail.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 12px;\n"
"}")
        self.frame_customer_detail.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_customer_detail.setFrameShadow(QFrame.Shadow.Raised)
        self.lbl_customer_detail_title = QLabel(self.frame_customer_detail)
        self.lbl_customer_detail_title.setObjectName(u"lbl_customer_detail_title")
        self.lbl_customer_detail_title.setGeometry(QRect(20, 15, 200, 30))
        font1 = QFont()
        font1.setPointSize(16)
        font1.setBold(True)
        self.lbl_customer_detail_title.setFont(font1)
        self.lbl_customer_detail_title.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 12px;\n"
"}")
        self.lbl_customer_detail_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_customer_id_title = QLabel(self.frame_customer_detail)
        self.lbl_customer_id_title.setObjectName(u"lbl_customer_id_title")
        self.lbl_customer_id_title.setGeometry(QRect(40, 70, 100, 30))
        self.lbl_customer_id_title.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.lbl_customer_id_title.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.lbl_customer_name_title = QLabel(self.frame_customer_detail)
        self.lbl_customer_name_title.setObjectName(u"lbl_customer_name_title")
        self.lbl_customer_name_title.setGeometry(QRect(40, 120, 100, 30))
        self.lbl_customer_name_title.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.lbl_customer_name_title.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.lbl_customer_phone_title = QLabel(self.frame_customer_detail)
        self.lbl_customer_phone_title.setObjectName(u"lbl_customer_phone_title")
        self.lbl_customer_phone_title.setGeometry(QRect(40, 170, 100, 30))
        self.lbl_customer_phone_title.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.lbl_customer_phone_title.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.lbl_customer_email_title = QLabel(self.frame_customer_detail)
        self.lbl_customer_email_title.setObjectName(u"lbl_customer_email_title")
        self.lbl_customer_email_title.setGeometry(QRect(500, 70, 100, 30))
        self.lbl_customer_email_title.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.lbl_customer_email_title.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.lbl_customer_last_visit_title = QLabel(self.frame_customer_detail)
        self.lbl_customer_last_visit_title.setObjectName(u"lbl_customer_last_visit_title")
        self.lbl_customer_last_visit_title.setGeometry(QRect(500, 120, 100, 30))
        self.lbl_customer_last_visit_title.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.lbl_customer_last_visit_title.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.lbl_customer_visit_count_title = QLabel(self.frame_customer_detail)
        self.lbl_customer_visit_count_title.setObjectName(u"lbl_customer_visit_count_title")
        self.lbl_customer_visit_count_title.setGeometry(QRect(500, 170, 100, 30))
        self.lbl_customer_visit_count_title.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.lbl_customer_visit_count_title.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.pushButton = QPushButton(self.frame_customer_detail)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setGeometry(QRect(1050, 90, 120, 45))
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
        self.pushButton_2 = QPushButton(self.frame_customer_detail)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setGeometry(QRect(1050, 150, 120, 45))
        self.pushButton_2.setStyleSheet(u"QPushButton {\n"
"    background-color: #2B2B2B;\n"
"    color: white;\n"
"    border: none;\n"
"    border-radius: 8px;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #404040;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #1A1A1A;\n"
"}")
        self.edit_customer_id = QLineEdit(self.frame_customer_detail)
        self.edit_customer_id.setObjectName(u"edit_customer_id")
        self.edit_customer_id.setGeometry(QRect(150, 70, 250, 35))
        self.edit_customer_id.setStyleSheet(u"QLineEdit {\n"
"    background-color: #F5F5F5;\n"
"    border: 1px solid #D8D8D8;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"}")
        self.edit_customer_name = QLineEdit(self.frame_customer_detail)
        self.edit_customer_name.setObjectName(u"edit_customer_name")
        self.edit_customer_name.setGeometry(QRect(150, 120, 250, 35))
        self.edit_customer_name.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.edit_customer_phone = QLineEdit(self.frame_customer_detail)
        self.edit_customer_phone.setObjectName(u"edit_customer_phone")
        self.edit_customer_phone.setGeometry(QRect(150, 170, 250, 35))
        self.edit_customer_phone.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.edit_customer_email = QLineEdit(self.frame_customer_detail)
        self.edit_customer_email.setObjectName(u"edit_customer_email")
        self.edit_customer_email.setGeometry(QRect(610, 70, 250, 35))
        self.edit_customer_email.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.edit_customer_last_visit = QLineEdit(self.frame_customer_detail)
        self.edit_customer_last_visit.setObjectName(u"edit_customer_last_visit")
        self.edit_customer_last_visit.setGeometry(QRect(610, 120, 180, 35))
        self.edit_customer_last_visit.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.edit_customer_visit_count = QLineEdit(self.frame_customer_detail)
        self.edit_customer_visit_count.setObjectName(u"edit_customer_visit_count")
        self.edit_customer_visit_count.setGeometry(QRect(610, 170, 120, 35))
        self.edit_customer_visit_count.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.tab_main_container.addTab(self.tab_guest, "")
        # 예약 관리 탭
        self.tab_reservation = QWidget()
        self.tab_reservation.setObjectName(u"tab_reservation")
        self.frame_booking_list = QFrame(self.tab_reservation)
        self.frame_booking_list.setObjectName(u"frame_booking_list")
        self.frame_booking_list.setGeometry(QRect(20, 100, 1320, 380))
        self.frame_booking_list.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 10px;\n"
"}")
        self.frame_booking_list.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_booking_list.setFrameShadow(QFrame.Shadow.Raised)
        self.table_booking_list = QTableWidget(self.frame_booking_list)
        self.table_booking_list.setObjectName(u"table_booking_list")
        self.table_booking_list.setGeometry(QRect(10, 10, 1300, 360))
        self.table_booking_list.setStyleSheet(u"QTableWidget {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 10px;\n"
"    gridline-color: #E5D3BF;\n"
"    selection-background-color: #D7B899;\n"
"    selection-color: black;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color: #8B5A2B;\n"
"    color: white;\n"
"    padding: 5px;\n"
"    border: none;\n"
"    font-weight: bold;\n"
"}")
        self.frame_booking_detail = QFrame(self.tab_reservation)
        self.frame_booking_detail.setObjectName(u"frame_booking_detail")
        self.frame_booking_detail.setGeometry(QRect(20, 500, 1320, 280))
        self.frame_booking_detail.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 12px;\n"
"}")
        self.frame_booking_detail.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_booking_detail.setFrameShadow(QFrame.Shadow.Raised)
        self.lbl_booking_detail_title = QLabel(self.frame_booking_detail)
        self.lbl_booking_detail_title.setObjectName(u"lbl_booking_detail_title")
        self.lbl_booking_detail_title.setGeometry(QRect(20, 15, 200, 30))
        self.lbl_booking_detail_title.setFont(font1)
        self.lbl_booking_detail_title.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 12px;\n"
"}")
        self.lbl_booking_detail_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_booking_id_title = QLabel(self.frame_booking_detail)
        self.lbl_booking_id_title.setObjectName(u"lbl_booking_id_title")
        self.lbl_booking_id_title.setGeometry(QRect(40, 70, 100, 30))
        self.lbl_booking_id_title.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.lbl_booking_id_title.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.lbl_booking_customer_name_title = QLabel(self.frame_booking_detail)
        self.lbl_booking_customer_name_title.setObjectName(u"lbl_booking_customer_name_title")
        self.lbl_booking_customer_name_title.setGeometry(QRect(40, 170, 100, 30))
        self.lbl_booking_customer_name_title.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.lbl_booking_customer_name_title.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.lbl_booking_phone_title = QLabel(self.frame_booking_detail)
        self.lbl_booking_phone_title.setObjectName(u"lbl_booking_phone_title")
        self.lbl_booking_phone_title.setGeometry(QRect(40, 220, 100, 30))
        self.lbl_booking_phone_title.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.lbl_booking_phone_title.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.lbl_booking_room_type_title = QLabel(self.frame_booking_detail)
        self.lbl_booking_room_type_title.setObjectName(u"lbl_booking_room_type_title")
        self.lbl_booking_room_type_title.setGeometry(QRect(430, 70, 100, 30))
        self.lbl_booking_room_type_title.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.lbl_booking_room_type_title.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.lbl_booking_checkin_title = QLabel(self.frame_booking_detail)
        self.lbl_booking_checkin_title.setObjectName(u"lbl_booking_checkin_title")
        self.lbl_booking_checkin_title.setGeometry(QRect(430, 120, 100, 30))
        self.lbl_booking_checkin_title.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.lbl_booking_checkin_title.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.lbl_booking_checkout_title = QLabel(self.frame_booking_detail)
        self.lbl_booking_checkout_title.setObjectName(u"lbl_booking_checkout_title")
        self.lbl_booking_checkout_title.setGeometry(QRect(430, 170, 100, 30))
        self.lbl_booking_checkout_title.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.lbl_booking_checkout_title.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.btn_booking_update = QPushButton(self.frame_booking_detail)
        self.btn_booking_update.setObjectName(u"btn_booking_update")
        self.btn_booking_update.setGeometry(QRect(1180, 70, 100, 45))
        self.btn_booking_update.setStyleSheet(u"QPushButton {\n"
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
        self.btn_booking_cancel = QPushButton(self.frame_booking_detail)
        self.btn_booking_cancel.setObjectName(u"btn_booking_cancel")
        self.btn_booking_cancel.setGeometry(QRect(1180, 125, 100, 45))
        self.btn_booking_cancel.setStyleSheet(u"QPushButton {\n"
"    background-color: #2C3E50;\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"   background-color: #34495E;\n"
"}")
        self.edit_booking_id = QLineEdit(self.frame_booking_detail)
        self.edit_booking_id.setObjectName(u"edit_booking_id")
        self.edit_booking_id.setGeometry(QRect(150, 70, 250, 35))
        self.edit_booking_id.setStyleSheet(u"QLineEdit {\n"
"    background-color: #F5F5F5;\n"
"    border: 1px solid #D8D8D8;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"}")
        self.edit_booking_customer_name = QLineEdit(self.frame_booking_detail)
        self.edit_booking_customer_name.setObjectName(u"edit_booking_customer_name")
        self.edit_booking_customer_name.setGeometry(QRect(150, 170, 250, 35))
        self.edit_booking_customer_name.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.edit_booking_phone = QLineEdit(self.frame_booking_detail)
        self.edit_booking_phone.setObjectName(u"edit_booking_phone")
        self.edit_booking_phone.setGeometry(QRect(150, 220, 250, 35))
        self.edit_booking_phone.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.btn_booking_delete = QPushButton(self.frame_booking_detail)
        self.btn_booking_delete.setObjectName(u"btn_booking_delete")
        self.btn_booking_delete.setGeometry(QRect(1180, 180, 100, 45))
        self.btn_booking_delete.setStyleSheet(u"QPushButton {\n"
"    background-color: #7B241C;\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    font-weight: bold;\n"
"}\n"
"background-color: #922B21;")
        self.lbl_booking_customer_id_title = QLabel(self.frame_booking_detail)
        self.lbl_booking_customer_id_title.setObjectName(u"lbl_booking_customer_id_title")
        self.lbl_booking_customer_id_title.setGeometry(QRect(40, 120, 100, 30))
        self.lbl_booking_customer_id_title.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.lbl_booking_customer_id_title.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.edit_booking_customer_id = QLineEdit(self.frame_booking_detail)
        self.edit_booking_customer_id.setObjectName(u"edit_booking_customer_id")
        self.edit_booking_customer_id.setGeometry(QRect(150, 120, 250, 35))
        self.edit_booking_customer_id.setStyleSheet(u"QLineEdit {\n"
"    background-color: #F5F5F5;\n"
"    border: 1px solid #D8D8D8;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"}")
        self.combo_booking_room_type = QComboBox(self.frame_booking_detail)
        self.combo_booking_room_type.setObjectName(u"combo_booking_room_type")
        self.combo_booking_room_type.setGeometry(QRect(540, 70, 180, 35))
        self.lbl_booking_nights_title = QLabel(self.frame_booking_detail)
        self.lbl_booking_nights_title.setObjectName(u"lbl_booking_nights_title")
        self.lbl_booking_nights_title.setGeometry(QRect(430, 220, 100, 30))
        self.lbl_booking_nights_title.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.lbl_booking_nights_title.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.edit_booking_nights = QLineEdit(self.frame_booking_detail)
        self.edit_booking_nights.setObjectName(u"edit_booking_nights")
        self.edit_booking_nights.setGeometry(QRect(540, 220, 120, 35))
        self.edit_booking_nights.setStyleSheet(u"QLineEdit {\n"
"    background-color: #F5F5F5;\n"
"    border: 1px solid #D8D8D8;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"}")
        self.lbl_booking_email_title = QLabel(self.frame_booking_detail)
        self.lbl_booking_email_title.setObjectName(u"lbl_booking_email_title")
        self.lbl_booking_email_title.setGeometry(QRect(780, 70, 100, 30))
        self.lbl_booking_email_title.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.lbl_booking_email_title.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.edit_booking_email = QLineEdit(self.frame_booking_detail)
        self.edit_booking_email.setObjectName(u"edit_booking_email")
        self.edit_booking_email.setGeometry(QRect(890, 70, 250, 35))
        self.edit_booking_email.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.lbl_booking_price_title = QLabel(self.frame_booking_detail)
        self.lbl_booking_price_title.setObjectName(u"lbl_booking_price_title")
        self.lbl_booking_price_title.setGeometry(QRect(780, 120, 100, 30))
        self.lbl_booking_price_title.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.lbl_booking_price_title.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.edit_booking_price = QLineEdit(self.frame_booking_detail)
        self.edit_booking_price.setObjectName(u"edit_booking_price")
        self.edit_booking_price.setGeometry(QRect(890, 120, 180, 35))
        self.edit_booking_price.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.lbl_booking_memo_title = QLabel(self.frame_booking_detail)
        self.lbl_booking_memo_title.setObjectName(u"lbl_booking_memo_title")
        self.lbl_booking_memo_title.setGeometry(QRect(780, 170, 100, 30))
        self.lbl_booking_memo_title.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.lbl_booking_memo_title.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.text_booking_memo = QTextEdit(self.frame_booking_detail)
        self.text_booking_memo.setObjectName(u"text_booking_memo")
        self.text_booking_memo.setGeometry(QRect(890, 170, 250, 85))
        self.text_booking_memo.setAutoFillBackground(False)
        self.text_booking_memo.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 12px;\n"
"}")
        self.date_booking_checkin = QDateEdit(self.frame_booking_detail)
        self.date_booking_checkin.setObjectName(u"date_booking_checkin")
        self.date_booking_checkin.setGeometry(QRect(540, 120, 180, 35))
        self.date_booking_checkin.setStyleSheet(u"QDateEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 8px;\n"
"}")
        self.date_booking_checkout = QDateEdit(self.frame_booking_detail)
        self.date_booking_checkout.setObjectName(u"date_booking_checkout")
        self.date_booking_checkout.setGeometry(QRect(540, 170, 180, 35))
        self.date_booking_checkout.setStyleSheet(u"QDateEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 8px;\n"
"}")
        self.frame_booking_search = QFrame(self.tab_reservation)
        self.frame_booking_search.setObjectName(u"frame_booking_search")
        self.frame_booking_search.setGeometry(QRect(20, 20, 1320, 70))
        self.frame_booking_search.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 10px;\n"
"}")
        self.frame_booking_search.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_booking_search.setFrameShadow(QFrame.Shadow.Raised)
        self.edit_booking_search = QLineEdit(self.frame_booking_search)
        self.edit_booking_search.setObjectName(u"edit_booking_search")
        self.edit_booking_search.setGeometry(QRect(20, 15, 500, 40))
        self.edit_booking_search.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 12pt;\n"
"    color: #3B2415;\n"
"}\n"
"\n"
"QLineEdit:focus {\n"
"    border: 2px solid #8B5A2B;\n"
"}")
        # 고객 조회 버튼
        self.btn_guest_search_2 = QPushButton(self.frame_booking_search)
        # 고객 조회 버튼
        self.btn_guest_search_2.setObjectName(u"btn_guest_search_2")
        # 고객 조회 버튼
        self.btn_guest_search_2.setGeometry(QRect(570, 15, 100, 40))
        # 고객 조회 버튼
        self.btn_guest_search_2.setStyleSheet(u"QPushButton {\n"
"    background-color: #FFFFFF;\n"
"    border: 1px solid #8B5A2B;\n"
"    border-radius: 8px;\n"
"    color: #8B5A2B;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #F3E6D8;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #E4D2BF;\n"
"}")
        self.btn_guest_refresh_3 = QPushButton(self.frame_booking_search)
        self.btn_guest_refresh_3.setObjectName(u"btn_guest_refresh_3")
        self.btn_guest_refresh_3.setGeometry(QRect(730, 15, 100, 40))
        self.btn_guest_refresh_3.setStyleSheet(u"QPushButton {\n"
"    background-color: #FFFFFF;\n"
"    border: 1px solid #8B5A2B;\n"
"    border-radius: 8px;\n"
"    color: #8B5A2B;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #F3E6D8;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #E4D2BF;\n"
"}")
        self.btn_guest_refresh_4 = QPushButton(self.frame_booking_search)
        self.btn_guest_refresh_4.setObjectName(u"btn_guest_refresh_4")
        self.btn_guest_refresh_4.setGeometry(QRect(890, 15, 100, 40))
        self.btn_guest_refresh_4.setStyleSheet(u"QPushButton {\n"
"    background-color: #8B5A2B;\n"
"    border: none;\n"
"    border-radius: 8px;\n"
"    color: white;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #6B3F1D;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #5A3218;\n"
"}")
        self.tab_main_container.addTab(self.tab_reservation, "")
        # 객실 관리 탭
        self.tab_room = QWidget()
        self.tab_room.setObjectName(u"tab_room")
        self.frame_room_search = QFrame(self.tab_room)
        self.frame_room_search.setObjectName(u"frame_room_search")
        self.frame_room_search.setGeometry(QRect(20, 20, 1320, 70))
        self.frame_room_search.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 10px;\n"
"}")
        self.frame_room_search.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_room_search.setFrameShadow(QFrame.Shadow.Raised)
        self.edit_room_search = QLineEdit(self.frame_room_search)
        self.edit_room_search.setObjectName(u"edit_room_search")
        self.edit_room_search.setGeometry(QRect(20, 15, 600, 40))
        self.edit_room_search.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 12pt;\n"
"    color: #3B2415;\n"
"}\n"
"\n"
"QLineEdit:focus {\n"
"    border: 2px solid #8B5A2B;\n"
"}")
        self.btn_room_refresh = QPushButton(self.frame_room_search)
        self.btn_room_refresh.setObjectName(u"btn_room_refresh")
        self.btn_room_refresh.setGeometry(QRect(930, 15, 120, 40))
        self.btn_room_refresh.setStyleSheet(u"QPushButton {\n"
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
        self.btn_room_status_change = QPushButton(self.frame_room_search)
        self.btn_room_status_change.setObjectName(u"btn_room_status_change")
        self.btn_room_status_change.setGeometry(QRect(1070, 15, 120, 40))
        self.btn_room_status_change.setStyleSheet(u"QPushButton {\n"
"    background-color: #2C3E50;\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    font-weight: bold;\n"
"}\n"
"background-color: #34495E;")
        self.btn_room_search = QPushButton(self.frame_room_search)
        self.btn_room_search.setObjectName(u"btn_room_search")
        self.btn_room_search.setGeometry(QRect(810, 15, 100, 40))
        self.btn_room_search.setStyleSheet(u"QPushButton {\n"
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
        self.frame_room_list = QFrame(self.tab_room)
        self.frame_room_list.setObjectName(u"frame_room_list")
        self.frame_room_list.setGeometry(QRect(20, 100, 1320, 330))
        self.frame_room_list.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 12px;\n"
"}")
        self.frame_room_list.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_room_list.setFrameShadow(QFrame.Shadow.Raised)
        self.table_room_list = QTableWidget(self.frame_room_list)
        self.table_room_list.setObjectName(u"table_room_list")
        self.table_room_list.setGeometry(QRect(10, 10, 1300, 310))
        self.table_room_list.setStyleSheet(u"QTableWidget {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    gridline-color: #E5D3BF;\n"
"    selection-background-color: #D7B899;\n"
"    selection-color: black;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color: #8B5A2B;\n"
"    color: white;\n"
"    padding: 6px;\n"
"    border: none;\n"
"    font-weight: bold;\n"
"}")
        self.frame_room_detail = QFrame(self.tab_room)
        self.frame_room_detail.setObjectName(u"frame_room_detail")
        self.frame_room_detail.setGeometry(QRect(20, 450, 1320, 280))
        self.frame_room_detail.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 12px;\n"
"}")
        self.frame_room_detail.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_room_detail.setFrameShadow(QFrame.Shadow.Raised)
        self.lbl_room_floor_title = QLabel(self.frame_room_detail)
        self.lbl_room_floor_title.setObjectName(u"lbl_room_floor_title")
        self.lbl_room_floor_title.setGeometry(QRect(40, 170, 100, 30))
        self.lbl_room_floor_title.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.lbl_room_floor_title.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.lbl_room_avg_price_title = QLabel(self.frame_room_detail)
        self.lbl_room_avg_price_title.setObjectName(u"lbl_room_avg_price_title")
        self.lbl_room_avg_price_title.setGeometry(QRect(40, 220, 100, 30))
        self.lbl_room_avg_price_title.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.lbl_room_avg_price_title.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.edit_room_number = QLineEdit(self.frame_room_detail)
        self.edit_room_number.setObjectName(u"edit_room_number")
        self.edit_room_number.setGeometry(QRect(150, 70, 220, 35))
        self.edit_room_number.setStyleSheet(u"QLineEdit {\n"
"    background-color: #F5F5F5;\n"
"    border: 1px solid #D8D8D8;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"}")
        self.lbl_room_type_title = QLabel(self.frame_room_detail)
        self.lbl_room_type_title.setObjectName(u"lbl_room_type_title")
        self.lbl_room_type_title.setGeometry(QRect(40, 120, 100, 30))
        self.lbl_room_type_title.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.lbl_room_type_title.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.edit_room_floor = QLineEdit(self.frame_room_detail)
        self.edit_room_floor.setObjectName(u"edit_room_floor")
        self.edit_room_floor.setGeometry(QRect(150, 170, 100, 35))
        self.edit_room_floor.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.edit_room_avg_price = QLineEdit(self.frame_room_detail)
        self.edit_room_avg_price.setObjectName(u"edit_room_avg_price")
        self.edit_room_avg_price.setGeometry(QRect(150, 220, 100, 35))
        self.edit_room_avg_price.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.edit_room_type = QLineEdit(self.frame_room_detail)
        self.edit_room_type.setObjectName(u"edit_room_type")
        self.edit_room_type.setGeometry(QRect(150, 120, 180, 35))
        self.edit_room_type.setStyleSheet(u"QLineEdit {\n"
"    background-color: #F5F5F5;\n"
"    border: 1px solid #D8D8D8;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"}")
        self.lbl_room_detail_title = QLabel(self.frame_room_detail)
        self.lbl_room_detail_title.setObjectName(u"lbl_room_detail_title")
        self.lbl_room_detail_title.setGeometry(QRect(20, 15, 200, 30))
        self.lbl_room_detail_title.setFont(font1)
        self.lbl_room_detail_title.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 12px;\n"
"}")
        self.lbl_room_detail_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_room_number_title = QLabel(self.frame_room_detail)
        self.lbl_room_number_title.setObjectName(u"lbl_room_number_title")
        self.lbl_room_number_title.setGeometry(QRect(40, 70, 100, 30))
        self.lbl_room_number_title.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.lbl_room_number_title.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.btn_room_update = QPushButton(self.frame_room_detail)
        self.btn_room_update.setObjectName(u"btn_room_update")
        self.btn_room_update.setGeometry(QRect(1000, 220, 120, 40))
        self.btn_room_update.setStyleSheet(u"QPushButton {\n"
"    background-color: #8B5A2B;\n"
"    color: white;\n"
"    border: none;\n"
"    border-radius: 8px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #6B3F1D;\n"
"}")
        self.btn_room_add = QPushButton(self.frame_room_detail)
        self.btn_room_add.setObjectName(u"btn_room_add")
        self.btn_room_add.setGeometry(QRect(1150, 220, 120, 40))
        self.btn_room_add.setStyleSheet(u"QPushButton {\n"
"    background-color: #8B5A2B;\n"
"    color: white;\n"
"    border: none;\n"
"    border-radius: 8px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #6B3F1D;\n"
"}")
        self.tab_main_container.addTab(self.tab_room, "")
        # 업그레이드 추천 탭
        self.tab_upgrade = QWidget()
        self.tab_upgrade.setObjectName(u"tab_upgrade")
        self.frame_upgrade_filter = QFrame(self.tab_upgrade)
        self.frame_upgrade_filter.setObjectName(u"frame_upgrade_filter")
        self.frame_upgrade_filter.setGeometry(QRect(20, 20, 1320, 70))
        self.frame_upgrade_filter.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 10px;\n"
"}")
        self.frame_upgrade_filter.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_upgrade_filter.setFrameShadow(QFrame.Shadow.Raised)
        self.btn_upgrade_refresh = QPushButton(self.frame_upgrade_filter)
        self.btn_upgrade_refresh.setObjectName(u"btn_upgrade_refresh")
        self.btn_upgrade_refresh.setGeometry(QRect(340, 15, 140, 40))
        self.btn_upgrade_refresh.setStyleSheet(u"QPushButton {\n"
"    background-color: white;\n"
"    color: #8B5A2B;\n"
"    border: 1px solid #8B5A2B;\n"
"    border-radius: 8px;\n"
"    font-weight: bold;\n"
"}")
        self.btn_upgrade_calculate = QPushButton(self.frame_upgrade_filter)
        self.btn_upgrade_calculate.setObjectName(u"btn_upgrade_calculate")
        self.btn_upgrade_calculate.setGeometry(QRect(500, 15, 120, 40))
        self.btn_upgrade_calculate.setStyleSheet(u"QPushButton {\n"
"    background-color: #D4A017;\n"
"    color: white;\n"
"    border: none;\n"
"    border-radius: 8px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #B8860B;\n"
"}")
        self.combo_upgrade_filter = QComboBox(self.frame_upgrade_filter)
        self.combo_upgrade_filter.addItem("")
        self.combo_upgrade_filter.addItem("")
        self.combo_upgrade_filter.addItem("")
        self.combo_upgrade_filter.addItem("")
        self.combo_upgrade_filter.addItem("")
        self.combo_upgrade_filter.setObjectName(u"combo_upgrade_filter")
        self.combo_upgrade_filter.setGeometry(QRect(20, 15, 300, 40))
        self.frame_upgrade_list = QFrame(self.tab_upgrade)
        self.frame_upgrade_list.setObjectName(u"frame_upgrade_list")
        self.frame_upgrade_list.setGeometry(QRect(20, 100, 1320, 380))
        self.frame_upgrade_list.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 10px;\n"
"}")
        self.frame_upgrade_list.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_upgrade_list.setFrameShadow(QFrame.Shadow.Raised)
        self.table_upgrade_list = QTableWidget(self.frame_upgrade_list)
        self.table_upgrade_list.setObjectName(u"table_upgrade_list")
        self.table_upgrade_list.setGeometry(QRect(10, 10, 1300, 360))
        self.table_upgrade_list.setStyleSheet(u"QTableWidget {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    gridline-color: #E5D3BF;\n"
"    selection-background-color: #D7B899;\n"
"    selection-color: black;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color: #8B5A2B;\n"
"    color: white;\n"
"    padding: 6px;\n"
"    border: none;\n"
"    font-weight: bold;\n"
"}")
        self.frame_upgrade_detail = QFrame(self.tab_upgrade)
        self.frame_upgrade_detail.setObjectName(u"frame_upgrade_detail")
        self.frame_upgrade_detail.setGeometry(QRect(20, 500, 1320, 250))
        self.frame_upgrade_detail.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 10px;\n"
"}")
        self.frame_upgrade_detail.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_upgrade_detail.setFrameShadow(QFrame.Shadow.Raised)
        self.lbl_upgrade_detail_title = QLabel(self.frame_upgrade_detail)
        self.lbl_upgrade_detail_title.setObjectName(u"lbl_upgrade_detail_title")
        self.lbl_upgrade_detail_title.setGeometry(QRect(20, 15, 200, 30))
        self.lbl_upgrade_detail_title.setFont(font1)
        self.lbl_upgrade_detail_title.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 12px;\n"
"}")
        self.lbl_upgrade_detail_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_upgrade_room_floor_title = QLabel(self.frame_upgrade_detail)
        self.lbl_upgrade_room_floor_title.setObjectName(u"lbl_upgrade_room_floor_title")
        self.lbl_upgrade_room_floor_title.setGeometry(QRect(430, 70, 100, 30))
        self.lbl_upgrade_room_floor_title.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.lbl_upgrade_room_floor_title.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.lbl_upgrade_room_type_title = QLabel(self.frame_upgrade_detail)
        self.lbl_upgrade_room_type_title.setObjectName(u"lbl_upgrade_room_type_title")
        self.lbl_upgrade_room_type_title.setGeometry(QRect(40, 120, 100, 30))
        self.lbl_upgrade_room_type_title.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.lbl_upgrade_room_type_title.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.edit_upgrade_room_floor = QLineEdit(self.frame_upgrade_detail)
        self.edit_upgrade_room_floor.setObjectName(u"edit_upgrade_room_floor")
        self.edit_upgrade_room_floor.setGeometry(QRect(540, 70, 220, 35))
        self.edit_upgrade_room_floor.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.edit_upgrade_avg_price = QLineEdit(self.frame_upgrade_detail)
        self.edit_upgrade_avg_price.setObjectName(u"edit_upgrade_avg_price")
        self.edit_upgrade_avg_price.setGeometry(QRect(540, 120, 100, 35))
        self.edit_upgrade_avg_price.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.lbl_upgrade_customer_name_title = QLabel(self.frame_upgrade_detail)
        self.lbl_upgrade_customer_name_title.setObjectName(u"lbl_upgrade_customer_name_title")
        self.lbl_upgrade_customer_name_title.setGeometry(QRect(40, 70, 100, 30))
        self.lbl_upgrade_customer_name_title.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.lbl_upgrade_customer_name_title.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.lbl_upgrade_avg_price_title = QLabel(self.frame_upgrade_detail)
        self.lbl_upgrade_avg_price_title.setObjectName(u"lbl_upgrade_avg_price_title")
        self.lbl_upgrade_avg_price_title.setGeometry(QRect(430, 120, 100, 30))
        self.lbl_upgrade_avg_price_title.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.lbl_upgrade_avg_price_title.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.edit_upgrade_room_type = QLineEdit(self.frame_upgrade_detail)
        self.edit_upgrade_room_type.setObjectName(u"edit_upgrade_room_type")
        self.edit_upgrade_room_type.setGeometry(QRect(150, 120, 180, 35))
        self.edit_upgrade_room_type.setStyleSheet(u"QLineEdit {\n"
"    background-color: #F5F5F5;\n"
"    border: 1px solid #D8D8D8;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"}")
        self.edit_upgrade_customer_name = QLineEdit(self.frame_upgrade_detail)
        self.edit_upgrade_customer_name.setObjectName(u"edit_upgrade_customer_name")
        self.edit_upgrade_customer_name.setGeometry(QRect(150, 70, 220, 35))
        self.edit_upgrade_customer_name.setStyleSheet(u"QLineEdit {\n"
"    background-color: #F5F5F5;\n"
"    border: 1px solid #D8D8D8;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"}")
        self.lbl_upgrade_reason_title = QLabel(self.frame_upgrade_detail)
        self.lbl_upgrade_reason_title.setObjectName(u"lbl_upgrade_reason_title")
        self.lbl_upgrade_reason_title.setGeometry(QRect(780, 70, 890, 30))
        self.lbl_upgrade_reason_title.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.lbl_upgrade_reason_title.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.edit_upgrade_reason = QLineEdit(self.frame_upgrade_detail)
        self.edit_upgrade_reason.setObjectName(u"edit_upgrade_reason")
        self.edit_upgrade_reason.setGeometry(QRect(890, 70, 300, 100))
        self.edit_upgrade_reason.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.tab_main_container.addTab(self.tab_upgrade, "")
        # 계정 정보 탭
        self.tab_profile = QWidget()
        self.tab_profile.setObjectName(u"tab_profile")
        self.frame_profile_detail = QFrame(self.tab_profile)
        self.frame_profile_detail.setObjectName(u"frame_profile_detail")
        self.frame_profile_detail.setGeometry(QRect(380, 30, 600, 600))
        self.frame_profile_detail.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 16px;\n"
"}")
        self.frame_profile_detail.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_profile_detail.setFrameShadow(QFrame.Shadow.Raised)
        self.lbl_profile_title = QLabel(self.frame_profile_detail)
        self.lbl_profile_title.setObjectName(u"lbl_profile_title")
        self.lbl_profile_title.setGeometry(QRect(180, 30, 240, 40))
        self.lbl_profile_title.setStyleSheet(u"QLabel {\n"
"    color: #6B3F1D;\n"
"    font-size: 18pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}")
        self.lbl_profile_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_profile_employee_id_title = QLabel(self.frame_profile_detail)
        self.lbl_profile_employee_id_title.setObjectName(u"lbl_profile_employee_id_title")
        self.lbl_profile_employee_id_title.setGeometry(QRect(70, 110, 100, 30))
        self.lbl_profile_employee_id_title.setStyleSheet(u"QLabel {\n"
"    color: #6B3F1D;\n"
"    font-size: 15pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}")
        self.lbl_profile_employee_id_title.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.edit_profile_employee_id = QLineEdit(self.frame_profile_detail)
        self.edit_profile_employee_id.setObjectName(u"edit_profile_employee_id")
        self.edit_profile_employee_id.setGeometry(QRect(210, 110, 300, 30))
        self.edit_profile_employee_id.setStyleSheet(u"QLineEdit[readOnly=\"true\"] {\n"
"    background-color: #F5F3EF;\n"
"    border: 1px solid #D6C6B8;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    color: #666666;\n"
"    font-size: 11pt;\n"
"}")
        self.lbl_profile_login_id_title = QLabel(self.frame_profile_detail)
        self.lbl_profile_login_id_title.setObjectName(u"lbl_profile_login_id_title")
        self.lbl_profile_login_id_title.setGeometry(QRect(70, 160, 100, 30))
        self.lbl_profile_login_id_title.setStyleSheet(u"QLabel {\n"
"    color: #6B3F1D;\n"
"    font-size: 15pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}")
        self.lbl_profile_login_id_title.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.edit_profile_login_id = QLineEdit(self.frame_profile_detail)
        self.edit_profile_login_id.setObjectName(u"edit_profile_login_id")
        self.edit_profile_login_id.setGeometry(QRect(210, 160, 300, 30))
        self.edit_profile_login_id.setStyleSheet(u"QLineEdit[readOnly=\"true\"] {\n"
"    background-color: #F5F3EF;\n"
"    border: 1px solid #D6C6B8;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    color: #666666;\n"
"    font-size: 11pt;\n"
"}")
        self.lbl_profile_name_title = QLabel(self.frame_profile_detail)
        self.lbl_profile_name_title.setObjectName(u"lbl_profile_name_title")
        self.lbl_profile_name_title.setGeometry(QRect(70, 210, 100, 30))
        self.lbl_profile_name_title.setStyleSheet(u"QLabel {\n"
"    color: #6B3F1D;\n"
"    font-size: 15pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}")
        self.lbl_profile_name_title.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.edit_profile_name = QLineEdit(self.frame_profile_detail)
        self.edit_profile_name.setObjectName(u"edit_profile_name")
        self.edit_profile_name.setGeometry(QRect(210, 210, 300, 35))
        self.edit_profile_name.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    color: #3B2415;\n"
"}")
        self.lbl_profile_phone_title = QLabel(self.frame_profile_detail)
        self.lbl_profile_phone_title.setObjectName(u"lbl_profile_phone_title")
        self.lbl_profile_phone_title.setGeometry(QRect(70, 260, 100, 30))
        self.lbl_profile_phone_title.setStyleSheet(u"QLabel {\n"
"    color: #6B3F1D;\n"
"    font-size: 15pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}")
        self.lbl_profile_phone_title.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.edit_profile_phone = QLineEdit(self.frame_profile_detail)
        self.edit_profile_phone.setObjectName(u"edit_profile_phone")
        self.edit_profile_phone.setGeometry(QRect(210, 260, 300, 35))
        self.edit_profile_phone.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.lbl_profile_email_title = QLabel(self.frame_profile_detail)
        self.lbl_profile_email_title.setObjectName(u"lbl_profile_email_title")
        self.lbl_profile_email_title.setGeometry(QRect(70, 310, 100, 30))
        self.lbl_profile_email_title.setStyleSheet(u"QLabel {\n"
"    color: #6B3F1D;\n"
"    font-size: 15pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}")
        self.lbl_profile_email_title.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.edit_profile_email = QLineEdit(self.frame_profile_detail)
        self.edit_profile_email.setObjectName(u"edit_profile_email")
        self.edit_profile_email.setGeometry(QRect(210, 310, 300, 35))
        self.edit_profile_email.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.edit_profile_password = QLineEdit(self.frame_profile_detail)
        self.edit_profile_password.setObjectName(u"edit_profile_password")
        self.edit_profile_password.setGeometry(QRect(210, 360, 300, 35))
        self.edit_profile_password.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.edit_profile_role = QLineEdit(self.frame_profile_detail)
        self.edit_profile_role.setObjectName(u"edit_profile_role")
        self.edit_profile_role.setGeometry(QRect(210, 410, 300, 35))
        self.edit_profile_role.setStyleSheet(u"QLineEdit[readOnly=\"true\"] {\n"
"    background-color: #F5F3EF;\n"
"    border: 1px solid #D6C6B8;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    color: #666666;\n"
"    font-size: 11pt;\n"
"}")
        self.lbl_profile_password_title = QLabel(self.frame_profile_detail)
        self.lbl_profile_password_title.setObjectName(u"lbl_profile_password_title")
        self.lbl_profile_password_title.setGeometry(QRect(70, 360, 100, 30))
        self.lbl_profile_password_title.setStyleSheet(u"QLabel {\n"
"    color: #6B3F1D;\n"
"    font-size: 15pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}")
        self.lbl_profile_password_title.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.lbl_profile_role_title = QLabel(self.frame_profile_detail)
        self.lbl_profile_role_title.setObjectName(u"lbl_profile_role_title")
        self.lbl_profile_role_title.setGeometry(QRect(70, 410, 100, 30))
        self.lbl_profile_role_title.setStyleSheet(u"QLabel {\n"
"    color: #6B3F1D;\n"
"    font-size: 15pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}")
        self.lbl_profile_role_title.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.btn_profile_update = QPushButton(self.frame_profile_detail)
        self.btn_profile_update.setObjectName(u"btn_profile_update")
        self.btn_profile_update.setGeometry(QRect(210, 500, 140, 45))
        self.btn_profile_update.setStyleSheet(u"QPushButton {\n"
"    background-color: #8B5A2B;\n"
"    color: white;\n"
"    border: none;\n"
"    border-radius: 8px;\n"
"    font-weight: bold;\n"
"}")
        self.btn_profile_delete = QPushButton(self.frame_profile_detail)
        self.btn_profile_delete.setObjectName(u"btn_profile_delete")
        self.btn_profile_delete.setGeometry(QRect(370, 500, 140, 45))
        self.btn_profile_delete.setStyleSheet(u"QPushButton {\n"
"    background-color: #2C3E50;\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    font-weight: bold;\n"
"}\n"
"background-color: #34495E;")
        self.tab_main_container.addTab(self.tab_profile, "")
        MainWindow.setCentralWidget(self.central_widget)

        self.retranslateUi(MainWindow)

        self.tab_main_container.setCurrentIndex(0)



        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.lbl_today_status_title.setText(QCoreApplication.translate("MainWindow", u"\uc624\ub298 \ud604\ud669 ", None))
        self.lbl_available_rooms_box.setText(QCoreApplication.translate("MainWindow", u"\uc0ac\uc6a9 \uac00\ub2a5 \uac1d\uc2e4", None))
        self.lbl_checkin_box.setText(QCoreApplication.translate("MainWindow", u"\uccb4\ud06c\uc778 \uc608\uc815", None))
        self.lbl_checkout_box.setText(QCoreApplication.translate("MainWindow", u"\uccb4\ud06c\uc544\uc6c3 \uc608\uc815", None))
        self.lbl_upgrade_box.setText(QCoreApplication.translate("MainWindow", u"\uc5c5\uadf8\ub808\uc774\ub4dc \ub300\uc0c1", None))
        self.lbl_available_room_count.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.lbl_checkin_count.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.lbl_upgrade_count.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.lbl_checkout_count.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.lbl_room_status_title.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4 \ud604\ud669", None))
        self.lbl_total_rooms_box.setText(QCoreApplication.translate("MainWindow", u"\U0001f514 Total Rooms", None))
        self.lbl_out_of_order_box.setText(QCoreApplication.translate("MainWindow", u"\U0001f6ab Out Of Order", None))
        self.lbl_vacant_clean_box.setText(QCoreApplication.translate("MainWindow", u"\U0001f7e2 Vacant Clean", None))
        self.lbl_vacant_dirty_box.setText(QCoreApplication.translate("MainWindow", u"\U0001f7e1 Vacant Dirty", None))
        self.lbl_occupied_clean_box.setText(QCoreApplication.translate("MainWindow", u"\U0001f535 Occupied Clean", None))
        self.lbl_out_of_order_count.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.lbl_vacant_dirty_count.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.lbl_total_rooms_count.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.lbl_vacant_clean_count.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.lbl_occupied_clean_count.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.tab_main_container.setTabText(self.tab_main_container.indexOf(self.tab_main), QCoreApplication.translate("MainWindow", u"\U0001f4ca \U0000ba54\U0000c778\U0000d654\U0000ba74", None))
        self.edit_customer_search.setText("")
        self.edit_customer_search.setPlaceholderText("고객번호, 고객명, 연락처 검색")
        self.btn_customer_search.setText(QCoreApplication.translate("MainWindow", u"\uc870\ud68c", None))
        self.btn_customer_refresh.setText(QCoreApplication.translate("MainWindow", u"\uc0c8\ub85c\uace0\uce68", None))
        self.btn_guest_refresh_2.setText(QCoreApplication.translate("MainWindow", u"\uace0\uac1d \ub4f1\ub85d", None))
        self.lbl_customer_detail_title.setText(QCoreApplication.translate("MainWindow", u"\uace0\uac1d \uc0c1\uc138 \uc815\ubcf4", None))
        self.lbl_customer_id_title.setText(QCoreApplication.translate("MainWindow", u"\uace0\uac1d\ubc88\ud638", None))
        self.lbl_customer_name_title.setText(QCoreApplication.translate("MainWindow", u"\uace0\uac1d\uba85", None))
        self.lbl_customer_phone_title.setText(QCoreApplication.translate("MainWindow", u"\uc5f0\ub77d\ucc98", None))
        self.lbl_customer_email_title.setText(QCoreApplication.translate("MainWindow", u"\uc774\uba54\uc77c", None))
        self.lbl_customer_last_visit_title.setText(QCoreApplication.translate("MainWindow", u"\ub9c8\uc9c0\ub9c9 \ubc29\ubb38\uc77c", None))
        self.lbl_customer_visit_count_title.setText(QCoreApplication.translate("MainWindow", u"\ubc29\ubb38 \ud69f\uc218", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"\uc218\uc815", None))
        self.pushButton_2.setText(QCoreApplication.translate("MainWindow", u"\uace0\uac1d \uc815\ubcf4 \uc0ad\uc81c", None))
        self.edit_customer_id.setText(QCoreApplication.translate("MainWindow", u"\uace0\uac1d \ubc88\ud638", None))
        self.edit_customer_name.setText(QCoreApplication.translate("MainWindow", u"\uace0\uac1d\uba85", None))
        self.edit_customer_phone.setText(QCoreApplication.translate("MainWindow", u"\uc5f0\ub77d\ucc98", None))
        self.edit_customer_email.setText(QCoreApplication.translate("MainWindow", u"\uc774\uba54\uc77c", None))
        self.edit_customer_last_visit.setText(QCoreApplication.translate("MainWindow", u"\ub9c8\uc9c0\ub9c9 \ubc29\ubb38\uc77c", None))
        self.edit_customer_visit_count.setText(QCoreApplication.translate("MainWindow", u"\ubc29\ubb38 \ud69f\uc218", None))
        self.tab_main_container.setTabText(self.tab_main_container.indexOf(self.tab_guest), QCoreApplication.translate("MainWindow", u"\U0001f464 \U0000ace0\U0000ac1d\U0000ad00\U0000b9ac", None))
        self.lbl_booking_detail_title.setText(QCoreApplication.translate("MainWindow", u"\uc608\uc57d \uc0c1\uc138 \uc815\ubcf4", None))
        self.lbl_booking_id_title.setText(QCoreApplication.translate("MainWindow", u"\uc608\uc57d\ubc88\ud638", None))
        self.lbl_booking_customer_name_title.setText(QCoreApplication.translate("MainWindow", u"\uace0\uac1d\uba85", None))
        self.lbl_booking_phone_title.setText(QCoreApplication.translate("MainWindow", u"\uc5f0\ub77d\ucc98", None))
        self.lbl_booking_room_type_title.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4\ud0c0\uc785", None))
        self.lbl_booking_checkin_title.setText(QCoreApplication.translate("MainWindow", u"\uccb4\ud06c\uc778", None))
        self.lbl_booking_checkout_title.setText(QCoreApplication.translate("MainWindow", u"\uccb4\ud06c\uc544\uc6c3", None))
        self.btn_booking_update.setText(QCoreApplication.translate("MainWindow", u"\uc218\uc815", None))
        self.btn_booking_cancel.setText(QCoreApplication.translate("MainWindow", u"\uc608\uc57d \ucde8\uc18c", None))
        self.edit_booking_id.setText(QCoreApplication.translate("MainWindow", u"\uc608\uc57d\ubc88\ud638", None))
        self.edit_booking_customer_name.setText(QCoreApplication.translate("MainWindow", u"\uace0\uac1d\uba85", None))
        self.edit_booking_phone.setText(QCoreApplication.translate("MainWindow", u"\uc5f0\ub77d\ucc98", None))
        self.btn_booking_delete.setText(QCoreApplication.translate("MainWindow", u"\uc608\uc57d \uc0ad\uc81c", None))
        self.lbl_booking_customer_id_title.setText(QCoreApplication.translate("MainWindow", u"\uace0\uac1d\ubc88\ud638", None))
        self.edit_booking_customer_id.setText(QCoreApplication.translate("MainWindow", u"\uc608\uc57d\ubc88\ud638", None))
        self.lbl_booking_nights_title.setText(QCoreApplication.translate("MainWindow", u"\uc219\ubc15\uc77c\uc218", None))
        self.edit_booking_nights.setText(QCoreApplication.translate("MainWindow", u"\ub0a0\uc9dc", None))
        self.lbl_booking_email_title.setText(QCoreApplication.translate("MainWindow", u"\uc774\uba54\uc77c", None))
        self.edit_booking_email.setText(QCoreApplication.translate("MainWindow", u"\uc774\uba54\uc77c", None))
        self.lbl_booking_price_title.setText(QCoreApplication.translate("MainWindow", u"\uc608\uc57d\uae08\uc561", None))
        self.edit_booking_price.setText("")
        self.edit_booking_price.setPlaceholderText("예약금액 입력")
        self.lbl_booking_memo_title.setText(QCoreApplication.translate("MainWindow", u"\uba54\ubaa8(\ube44\uace0)", None))
        self.edit_booking_search.setText("")
        self.edit_booking_search.setPlaceholderText("예약번호, 고객명 검색")
        # 고객 조회 버튼
        self.btn_guest_search_2.setText(QCoreApplication.translate("MainWindow", u"\uc870\ud68c", None))
        self.btn_guest_refresh_3.setText(QCoreApplication.translate("MainWindow", u"\uc0c8\ub85c\uace0\uce68", None))
        self.btn_guest_refresh_4.setText(QCoreApplication.translate("MainWindow", u"\uc608\uc57d \uc0dd\uc131", None))
        self.tab_main_container.setTabText(self.tab_main_container.indexOf(self.tab_reservation), QCoreApplication.translate("MainWindow", u"\U0001f4c5 \U0000c608\U0000c57d\U0000ad00\U0000b9ac", None))
        self.edit_room_search.setText("")
        self.edit_room_search.setPlaceholderText("객실번호 또는 객실타입, 층수 검색")
        self.btn_room_refresh.setText(QCoreApplication.translate("MainWindow", u"\uc0c8\ub85c\uace0\uce68", None))
        self.btn_room_status_change.setText(QCoreApplication.translate("MainWindow", u"\uc0c1\ud0dc\ubcc0\uacbd", None))
        self.btn_room_search.setText(QCoreApplication.translate("MainWindow", u"\uac80\uc0c9", None))
        self.lbl_room_floor_title.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4\uce35", None))
        self.lbl_room_avg_price_title.setText(QCoreApplication.translate("MainWindow", u"\ud3c9\uade0 \uac1d\ub2e8\uac00", None))
        self.edit_room_number.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4 \ubc88\ud638", None))
        self.lbl_room_type_title.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4 \ud0c0\uc785", None))
        self.edit_room_floor.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4\uce35", None))
        self.edit_room_avg_price.setText(QCoreApplication.translate("MainWindow", u"\ud3c9\uade0 \uac1d\ub2e8\uac00", None))
        self.edit_room_type.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4 \ud0c0\uc785", None))
        self.lbl_room_detail_title.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4 \uc0c1\uc138 \uc815\ubcf4", None))
        self.lbl_room_number_title.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4 \ubc88\ud638", None))
        self.btn_room_update.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4 \uc815\ubcf4 \uc218\uc815", None))
        self.btn_room_add.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4 \uc815\ubcf4 \ub4f1\ub85d", None))
        self.tab_main_container.setTabText(self.tab_main_container.indexOf(self.tab_room), QCoreApplication.translate("MainWindow", u"\U0001f6cf\U0000fe0f \U0000ac1d\U0000c2e4\U0000ad00\U0000b9ac", None))
        self.btn_upgrade_refresh.setText(QCoreApplication.translate("MainWindow", u"\uc0c8\ub85c\uace0\uce68", None))
        self.btn_upgrade_calculate.setText(QCoreApplication.translate("MainWindow", u"\ucd94\ucc9c \uacc4\uc0b0", None))
        self.combo_upgrade_filter.setItemText(0, QCoreApplication.translate("MainWindow", u"Total", None))
        self.combo_upgrade_filter.setItemText(1, QCoreApplication.translate("MainWindow", u"High rate", None))
        self.combo_upgrade_filter.setItemText(2, QCoreApplication.translate("MainWindow", u"early booking", None))
        self.combo_upgrade_filter.setItemText(3, QCoreApplication.translate("MainWindow", u"visit count", None))
        self.combo_upgrade_filter.setItemText(4, QCoreApplication.translate("MainWindow", u"long term", None))

        self.lbl_upgrade_detail_title.setText(QCoreApplication.translate("MainWindow", u"\ucd94\ucc9c \uc0c1\uc138 \uc815\ubcf4", None))
        self.lbl_upgrade_room_floor_title.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4\uce35", None))
        self.lbl_upgrade_room_type_title.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4 \ud0c0\uc785", None))
        self.edit_upgrade_room_floor.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4\uce35", None))
        self.edit_upgrade_avg_price.setText(QCoreApplication.translate("MainWindow", u"\ud3c9\uade0 \uac1d\ub2e8\uac00", None))
        self.lbl_upgrade_customer_name_title.setText(QCoreApplication.translate("MainWindow", u"\uace0\uac1d\uba85", None))
        self.lbl_upgrade_avg_price_title.setText(QCoreApplication.translate("MainWindow", u"\ud3c9\uade0 \uac1d\ub2e8\uac00", None))
        self.edit_upgrade_room_type.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4 \ud0c0\uc785", None))
        self.edit_upgrade_customer_name.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4 \ubc88\ud638", None))
        self.lbl_upgrade_reason_title.setText(QCoreApplication.translate("MainWindow", u"\ucd94\ucc9c \uc0ac\uc720", None))
        self.edit_upgrade_reason.setText("")
        self.tab_main_container.setTabText(self.tab_main_container.indexOf(self.tab_upgrade), QCoreApplication.translate("MainWindow", u"\u2b50 \uc5c5\uadf8\ub808\uc774\ub4dc \ucd94\ucc9c", None))
        self.lbl_profile_title.setText(QCoreApplication.translate("MainWindow", u"\uacc4\uc815 \uc815\ubcf4 \uc124\uc815", None))
        self.lbl_profile_employee_id_title.setText(QCoreApplication.translate("MainWindow", u"\uc0ac\uc6d0\ubc88\ud638", None))
        self.edit_profile_employee_id.setText("")
        self.lbl_profile_login_id_title.setText(QCoreApplication.translate("MainWindow", u"\uc544\uc774\ub514", None))
        self.lbl_profile_name_title.setText(QCoreApplication.translate("MainWindow", u"\uc774\ub984", None))
        self.lbl_profile_phone_title.setText(QCoreApplication.translate("MainWindow", u"\uc5f0\ub77d\ucc98", None))
        self.lbl_profile_email_title.setText(QCoreApplication.translate("MainWindow", u"\uc774\uba54\uc77c", None))
        self.lbl_profile_password_title.setText(QCoreApplication.translate("MainWindow", u"\ube44\ubc00\ubc88\ud638", None))
        self.lbl_profile_role_title.setText(QCoreApplication.translate("MainWindow", u"\uad8c\ud55c", None))
        self.btn_profile_update.setText(QCoreApplication.translate("MainWindow", u"\uc218\uc815", None))
        self.btn_profile_delete.setText(QCoreApplication.translate("MainWindow", u"\uc0ad\uc81c", None))
        self.tab_main_container.setTabText(self.tab_main_container.indexOf(self.tab_profile), QCoreApplication.translate("MainWindow", u"\u2699\ufe0f \uacc4\uc815\uc815\ubcf4", None))
    # retranslateUi


# window/booking_popup_window.py

from PySide6.QtWidgets import QDialog, QMessageBox, QLabel, QLineEdit
from PySide6.QtCore import QDate

from view.booking_view import Ui_booking
from model.booking_model import BookingModel
from model.customer_model import CustomerModel


class BookingPopupWindow(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)

        # 예약 등록 UI 연결
        self.ui = Ui_booking()
        self.ui.setupUi(self)
        # 일자별 RATE 입력 영역 숨기기
        self.ui.frame_reservation_memo_2.hide()

        # 고객 정보 프레임 크기 조정
        self.ui.frame_customer_lookup.setGeometry(30, 80, 330, 360)

        # 예약 정보 프레임 크기 조정
        self.ui.frame_reservation_input.setGeometry(380, 80, 310, 360)

        # 메모 프레임 위치 조정
        self.ui.frame_internal_memo.setGeometry(30, 465, 660, 100)

        # 등록 버튼 위치 조정
        self.ui.pushButton.setGeometry(300, 600, 140, 42)

        # 모델 연결
        self.booking_model = BookingModel()
        self.customer_model = CustomerModel()

        # 저장 후 메인 화면 새로고침을 위해 부모 저장
        self.parent_window = parent

        # 객실 타입 콤보박스 초기화
        self.room_type_list = []
        self.load_room_types()

        # 날짜 기본값 설정
        self.ui.dateEdit.setDate(QDate.currentDate())
        self.ui.dateEdit_2.setDate(QDate.currentDate().addDays(1))
        self.ui.lineEdit_6.setText("1")
        # 예약금액 라벨 추가
        self.label_total_price = QLabel(self.ui.frame_reservation_input)
        self.label_total_price.setText("예약금액")
        self.label_total_price.setGeometry(20, 255, 80, 30)
        self.label_total_price.setStyleSheet("""
        QLabel {
            color: #5A3218;
            font-size: 11pt;
            font-weight: bold;
            border: none;
        }
        """)

        # 예약금액 입력창 추가
        self.edit_total_price = QLineEdit(self.ui.frame_reservation_input)
        self.edit_total_price.setGeometry(115, 252, 160, 35)
        self.edit_total_price.setPlaceholderText("예약금액 입력")
        self.edit_total_price.setStyleSheet("""
        QLineEdit {
            background-color: white;
            border: 1px solid #C8A57E;
            border-radius: 8px;
            padding-left: 10px;
            font-size: 10pt;
            color: #3B2415;
        }
        QLineEdit:focus {
            border: 2px solid #8B5A2B;
        }
        """)


        # 버튼 연결
        self.ui.pushButton_3.clicked.connect(self.search_customer)
        self.ui.pushButton.clicked.connect(self.save_booking)

    def load_room_types(self):
        # 객실 타입 콤보박스 데이터 넣기
        self.ui.comboBox.clear()

        self.room_type_list = self.booking_model.get_room_types()

        for room_type in self.room_type_list:
            room_type_code = room_type[0]
            room_type_name = room_type[1]

            self.ui.comboBox.addItem(room_type_name, room_type_code)

    def search_customer(self):
        # 고객번호로 고객 조회
        customer_id = self.ui.lineEdit_2.text()

        if customer_id == "":
            QMessageBox.warning(self, "조회 오류", "고객번호를 입력해주세요.")
            return

        customer = self.customer_model.get_customer_by_id(customer_id)

        if customer is None:
            QMessageBox.warning(self, "조회 실패", "해당 고객번호의 고객이 없습니다.")
            return

        self.ui.lineEdit_3.setText(customer[1])
        self.ui.lineEdit_4.setText(customer[2])
        self.ui.lineEdit_5.setText(customer[3])

    def save_booking(self):

        customer_id = self.ui.lineEdit_2.text()
        room_type_code = self.ui.comboBox.currentData()
        checkin_date = self.ui.dateEdit.date().toString("yyyy-MM-dd")
        checkout_date = self.ui.dateEdit_2.date().toString("yyyy-MM-dd")
        nights = self.ui.lineEdit_6.text()
        memo = self.ui.textEdit.toPlainText()
        total_price = self.edit_total_price.text()

        # 고객번호 검사
        if customer_id == "":
            QMessageBox.warning(
                self, "입력 오류", "고객번호를 입력해주세요.")
            return

        # 객실타입 검사
        if room_type_code is None:
            QMessageBox.warning(
                self, "입력 오류", "객실타입을 선택해주세요.")
            return

        # 숙박일수 검사
        try:
            nights = int(nights)
        except ValueError:
            QMessageBox.warning(
                self, "입력 오류", "숙박일수는 숫자로 입력해주세요.")
            return

        if nights <= 0:
            QMessageBox.warning(
                self, "입력 오류", "숙박일수는 1 이상이어야 합니다.")
            return

        # 예약금액 검사
        try:
            total_price = int(total_price)
        except ValueError:
            QMessageBox.warning(
                self, "입력 오류", "예약금액은 숫자로 입력해주세요.")
            return

        if total_price <= 0:
            QMessageBox.warning(
                self, "입력 오류", "예약금액은 1원 이상이어야 합니다.")
            return

        # DB 저장
        self.booking_model.insert_booking(
            customer_id,
            room_type_code,
            checkin_date,
            checkout_date,
            nights,
            memo,
            total_price
        )

        QMessageBox.information(
            self, "등록 완료", "예약 정보가 등록되었습니다.")

        if self.parent_window is not None:
            self.parent_window.search_booking()
            self.parent_window.load_dashboard()

        self.close()
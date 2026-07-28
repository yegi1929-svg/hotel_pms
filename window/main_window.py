# window/main_window.py

from PySide6.QtWidgets import (
    QMainWindow,
    QTableWidgetItem,
    QMessageBox,
    QInputDialog,
    QLineEdit,
    QLabel,
    QComboBox,
)
from PySide6.QtCore import Qt, QDate

from view.main_view import ui_main

from model.customer_model import CustomerModel
from model.booking_model import BookingModel
from model.room_model import RoomModel
from model.dashboard_model import DashboardModel
from model.upgrade_model import UpgradeModel
from model.user_model import UserModel

from window.customer_popup_window import CustomerPopupWindow
from window.booking_popup_window import BookingPopupWindow
from window.addroom_window import AddRoomWindow


class MainWindow(QMainWindow):
    def __init__(self, login_user=None):
        super().__init__()

        # 로그인한 사용자 정보 저장
        # login_user가 없을 때도 테스트 실행이 가능하도록 기본값 처리
        self.login_user = login_user
        if login_user is not None:
            self.login_user_id = login_user[0]
            self.login_id = login_user[1]
            self.login_name = login_user[3]
            self.login_phone = login_user[4]
            self.login_email = login_user[5]
            self.login_role = login_user[6]
        else:
            self.login_user_id = None
            self.login_id = "admin"
            self.login_name = "admin"
            self.login_phone = ""
            self.login_email = ""
            self.login_role = "admin"

        # UI 연결
        self.ui = ui_main()
        self.ui.setupUi(self)

        # Model 연결
        self.customer_model = CustomerModel()
        self.booking_model = BookingModel()
        self.room_model = RoomModel()
        self.dashboard_model = DashboardModel()
        self.upgrade_model = UpgradeModel()
        self.user_model = UserModel()

        # 예약 상세 객실타입 콤보박스 초기화
        self.load_booking_room_types()

        # 버튼 연결
        self.connect_buttons()

        # 계정정보 탭 설정 및 현재 로그인 계정 정보 표시
        self.setup_profile_tab()
        self.load_profile_info()

        # 권한 적용
        self.apply_role_permission()

        # 실행 시 기본 조회
        self.load_dashboard()
        self.search_customer()
        self.search_booking()
        self.search_room()
        self.refresh_upgrade()

    def connect_buttons(self):
        # 고객관리 버튼 연결
        self.ui.btn_customer_search.clicked.connect(self.search_customer)
        self.ui.btn_customer_refresh.clicked.connect(self.search_customer)
        self.ui.btn_guest_refresh_2.clicked.connect(self.open_customer_popup)
        self.ui.pushButton.clicked.connect(self.update_customer)
        self.ui.pushButton_2.clicked.connect(self.delete_customer)

        # 고객 테이블 더블클릭
        self.ui.table_customer_list.cellDoubleClicked.connect(self.show_customer_detail)

        # 예약관리 버튼 연결
        self.ui.btn_guest_search_2.clicked.connect(self.search_booking)
        self.ui.btn_guest_refresh_3.clicked.connect(self.search_booking)
        self.ui.btn_guest_refresh_4.clicked.connect(self.open_booking_popup)
        self.ui.btn_booking_update.clicked.connect(self.update_booking)
        self.ui.btn_booking_cancel.clicked.connect(self.cancel_booking)
        self.ui.btn_booking_delete.clicked.connect(self.delete_booking)

        # 예약 테이블 더블클릭
        self.ui.table_booking_list.cellDoubleClicked.connect(self.show_booking_detail)

        # 객실관리 버튼 연결
        self.ui.btn_room_search.clicked.connect(self.search_room)
        self.ui.btn_room_refresh.clicked.connect(self.search_room)
        self.ui.btn_room_add.clicked.connect(self.open_room_popup)
        self.ui.btn_room_update.clicked.connect(self.update_room)
        self.ui.btn_room_status_change.clicked.connect(self.change_room_status)

        # 객실 테이블 더블클릭
        self.ui.table_room_list.cellDoubleClicked.connect(self.show_room_detail)

        # 업그레이드 추천 버튼 연결
        self.ui.btn_upgrade_refresh.clicked.connect(self.refresh_upgrade)
        self.ui.btn_upgrade_calculate.clicked.connect(self.calculate_upgrade)
        self.ui.table_upgrade_list.cellDoubleClicked.connect(self.show_upgrade_detail)

        # 계정정보 버튼 연결
        self.ui.btn_profile_update.clicked.connect(self.update_profile)
        self.ui.btn_profile_delete.clicked.connect(self.delete_profile)

    def apply_role_permission(self):
        # staff도 고객/예약/객실 조회와 수정은 가능하게 둔다.
        # 권한이 없는 기능은 버튼 비활성화가 아니라 실행 시 경고창으로 처리한다.
        pass

    def show_permission_warning(self):
        # 권한이 없는 기능을 실행하려고 할 때 보여줄 공통 경고창
        QMessageBox.warning(
            self,
            "권한 없음",
            "권한이 없습니다.\n관리자에게 문의해주세요."
        )

    def load_booking_room_types(self):
        # 예약 상세정보 객실타입 콤보박스에 객실타입 코드 넣기
        self.ui.combo_booking_room_type.clear()
        room_types = self.booking_model.get_room_types()

        for room_type in room_types:
            room_type_code = room_type[0]
            self.ui.combo_booking_room_type.addItem(str(room_type_code))

    # =========================
    # 메인화면
    # =========================

    def load_dashboard(self):
        # 오늘 현황 데이터 가져오기
        today_status = self.dashboard_model.get_today_status()

        available_rooms = today_status[0]
        checkin_count = today_status[1]
        checkout_count = today_status[2]
        upgrade_count = today_status[3]

        self.ui.lbl_available_room_count.setText(str(available_rooms))
        self.ui.lbl_checkin_count.setText(str(checkin_count))
        self.ui.lbl_checkout_count.setText(str(checkout_count))
        self.ui.lbl_upgrade_count.setText(str(upgrade_count))

        # 객실 현황 데이터 가져오기
        room_status = self.dashboard_model.get_room_status_count()

        ooo_count = room_status[0]
        vc_count = room_status[1]
        vd_count = room_status[2]
        oc_count = room_status[3]
        total_count = room_status[4]

        self.ui.lbl_out_of_order_count.setText(str(ooo_count))
        self.ui.lbl_vacant_clean_count.setText(str(vc_count))
        self.ui.lbl_vacant_dirty_count.setText(str(vd_count))
        self.ui.lbl_occupied_clean_count.setText(str(oc_count))
        self.ui.lbl_total_rooms_count.setText(str(total_count))

    # =========================
    # 고객관리
    # =========================

    def search_customer(self):
        # 검색창 값 가져오기
        keyword = self.ui.edit_customer_search.text()

        if keyword.strip() == "" or "검색" in keyword:
            customers = self.customer_model.get_all_customers()
        else:
            customers = self.customer_model.search_customers(keyword)

        self.ui.table_customer_list.setColumnCount(6)
        self.ui.table_customer_list.setHorizontalHeaderLabels([
            "고객번호",
            "고객명",
            "연락처",
            "이메일",
            "마지막 방문일",
            "방문횟수"
        ])

        self.ui.table_customer_list.setRowCount(len(customers))

        for row, customer in enumerate(customers):
            for col, value in enumerate(customer):
                item = QTableWidgetItem(str(value))
                item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                self.ui.table_customer_list.setItem(row, col, item)

        self.ui.table_customer_list.resizeColumnsToContents()

    def show_customer_detail(self, row, column):
        # 고객 상세정보 출력
        self.ui.edit_customer_id.setText(self.ui.table_customer_list.item(row, 0).text())
        self.ui.edit_customer_name.setText(self.ui.table_customer_list.item(row, 1).text())
        self.ui.edit_customer_phone.setText(self.ui.table_customer_list.item(row, 2).text())
        self.ui.edit_customer_email.setText(self.ui.table_customer_list.item(row, 3).text())
        self.ui.edit_customer_last_visit.setText(self.ui.table_customer_list.item(row, 4).text())
        self.ui.edit_customer_visit_count.setText(self.ui.table_customer_list.item(row, 5).text())

        # 수정 불가
        self.ui.edit_customer_id.setReadOnly(True)
        self.ui.edit_customer_last_visit.setReadOnly(True)
        self.ui.edit_customer_visit_count.setReadOnly(True)

        # 수정 가능
        self.ui.edit_customer_name.setReadOnly(False)
        self.ui.edit_customer_phone.setReadOnly(False)
        self.ui.edit_customer_email.setReadOnly(False)

    def update_customer(self):
        # 고객 수정
        customer_id = self.ui.edit_customer_id.text()
        customer_name = self.ui.edit_customer_name.text()
        phone = self.ui.edit_customer_phone.text()
        email = self.ui.edit_customer_email.text()

        if customer_id == "":
            QMessageBox.warning(self, "수정 오류", "수정할 고객을 먼저 선택해주세요.")
            return

        # customer_model이 이름 수정까지 지원하는 경우
        try:
            self.customer_model.update_customer(customer_id, customer_name, phone, email)
        except TypeError:
            # 기존 customer_model을 사용하는 경우 연락처/이메일만 수정
            self.customer_model.update_customer(customer_id, phone, email)

        QMessageBox.information(self, "수정 완료", "고객 정보가 수정되었습니다.")
        self.search_customer()
        self.search_booking()

    def delete_customer(self):
        # staff 계정은 고객 삭제 권한 없음
        if self.login_role == "staff":
            self.show_permission_warning()
            return

        customer_id = self.ui.edit_customer_id.text()

        if customer_id == "":
            QMessageBox.warning(self, "삭제 오류", "삭제할 고객을 먼저 선택해주세요.")
            return

        result = QMessageBox.question(
            self,
            "고객 삭제",
            "정말 고객 정보를 삭제하시겠습니까?",
            QMessageBox.Yes | QMessageBox.No
        )

        if result == QMessageBox.Yes:
            try:
                self.customer_model.delete_customer(customer_id)
                QMessageBox.information(self, "삭제 완료", "고객 정보가 삭제되었습니다.")
                self.search_customer()
            except Exception:
                QMessageBox.warning(self, "삭제 실패", "예약 이력이 있는 고객은 삭제할 수 없습니다.")

    def open_customer_popup(self):
        # 고객 등록 팝업 열기
        self.customer_popup = CustomerPopupWindow(self)
        self.customer_popup.show()

    # =========================
    # 예약관리
    # =========================

    def search_booking(self):
        # 검색창 값 가져오기
        keyword = self.ui.edit_booking_search.text()

        if keyword.strip() == "" or "검색" in keyword:
            bookings = self.booking_model.get_all_bookings()
        else:
            bookings = self.booking_model.search_bookings(keyword)

        self.ui.table_booking_list.setColumnCount(12)
        self.ui.table_booking_list.setHorizontalHeaderLabels([
            "예약번호", "고객번호", "고객명", "연락처", "객실타입", "체크인",
            "체크아웃", "숙박일수", "이메일", "예약금액", "메모", "상태"
        ])

        self.ui.table_booking_list.setRowCount(len(bookings))

        for row, booking in enumerate(bookings):
            for col, value in enumerate(booking):
                item = QTableWidgetItem(str(value))
                item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                self.ui.table_booking_list.setItem(row, col, item)

        self.ui.table_booking_list.resizeColumnsToContents()

    def show_booking_detail(self, row, column):
        # 예약 상세정보 출력
        self.ui.edit_booking_id.setText(self.ui.table_booking_list.item(row, 0).text())
        self.ui.edit_booking_customer_id.setText(self.ui.table_booking_list.item(row, 1).text())
        self.ui.edit_booking_customer_name.setText(self.ui.table_booking_list.item(row, 2).text())
        self.ui.edit_booking_phone.setText(self.ui.table_booking_list.item(row, 3).text())
        self.ui.combo_booking_room_type.setCurrentText(self.ui.table_booking_list.item(row, 4).text())

        # 체크인 / 체크아웃 날짜 가져오기
        checkin_date = self.ui.table_booking_list.item(row, 5).text()
        checkout_date = self.ui.table_booking_list.item(row, 6).text()

        # 날짜 문자열을 QDate로 변환해서 날짜 입력칸에 표시
        self.ui.date_booking_checkin.setDate(
            QDate.fromString(checkin_date, "yyyy-MM-dd")
        )
        self.ui.date_booking_checkout.setDate(
            QDate.fromString(checkout_date, "yyyy-MM-dd")
        )

        self.ui.edit_booking_nights.setText(self.ui.table_booking_list.item(row, 7).text())
        self.ui.edit_booking_email.setText(self.ui.table_booking_list.item(row, 8).text())
        self.ui.edit_booking_price.setText(self.ui.table_booking_list.item(row, 9).text())
        self.ui.text_booking_memo.setText(self.ui.table_booking_list.item(row, 10).text())

        # 수정 불가
        self.ui.edit_booking_id.setReadOnly(True)
        self.ui.edit_booking_customer_id.setReadOnly(True)

        # 수정 가능
        self.ui.edit_booking_customer_name.setReadOnly(False)
        self.ui.edit_booking_phone.setReadOnly(False)
        self.ui.edit_booking_email.setReadOnly(False)
        self.ui.edit_booking_price.setReadOnly(False)

    def update_booking(self):
        # 예약 수정
        booking_id = self.ui.edit_booking_id.text()
        customer_name = self.ui.edit_booking_customer_name.text()
        phone = self.ui.edit_booking_phone.text()
        email = self.ui.edit_booking_email.text()
        room_type_code = self.ui.combo_booking_room_type.currentText()
        memo = self.ui.text_booking_memo.toPlainText()
        total_price = self.ui.edit_booking_price.text()

        if booking_id == "":
            QMessageBox.warning(self, "수정 오류", "수정할 예약을 먼저 선택해주세요.")
            return

        try:
            total_price = int(total_price)
        except ValueError:
            QMessageBox.warning(self, "수정 오류", "예약금액은 숫자로 입력해주세요.")
            return

        self.booking_model.update_booking(
            booking_id,
            customer_name,
            phone,
            email,
            room_type_code,
            memo,
            total_price
        )

        QMessageBox.information(self, "수정 완료", "예약 정보가 수정되었습니다.")
        self.search_booking()
        self.search_customer()
        self.load_dashboard()

    def cancel_booking(self):
        # 예약 취소
        booking_id = self.ui.edit_booking_id.text()

        if booking_id == "":
            QMessageBox.warning(self, "취소 오류", "취소할 예약을 먼저 선택해주세요.")
            return

        self.booking_model.cancel_booking(booking_id)
        QMessageBox.information(self, "예약 취소", "예약 상태가 취소로 변경되었습니다.")
        self.search_booking()
        self.load_dashboard()
        self.refresh_upgrade()

    def delete_booking(self):
        # staff 계정은 예약 삭제 권한 없음
        if self.login_role == "staff":
            self.show_permission_warning()
            return

        booking_id = self.ui.edit_booking_id.text()

        if booking_id == "":
            QMessageBox.warning(self, "삭제 오류", "삭제할 예약을 먼저 선택해주세요.")
            return

        result = QMessageBox.question(
            self,
            "예약 삭제",
            "정말 예약 정보를 삭제하시겠습니까?",
            QMessageBox.Yes | QMessageBox.No
        )

        if result == QMessageBox.Yes:
            self.booking_model.delete_booking(booking_id)
            QMessageBox.information(self, "삭제 완료", "예약 정보가 삭제되었습니다.")
            self.search_booking()
            self.load_dashboard()
            self.refresh_upgrade()

    def open_booking_popup(self):
        # 예약 등록 팝업 열기
        self.booking_popup = BookingPopupWindow(self)
        self.booking_popup.show()

    # =========================
    # 객실관리
    # =========================

    def search_room(self):
        # 검색창 값 가져오기
        keyword = self.ui.edit_room_search.text()

        if keyword.strip() == "" or "검색" in keyword:
            rooms = self.room_model.get_all_rooms()
        else:
            rooms = self.room_model.search_rooms(keyword)

        self.ui.table_room_list.setColumnCount(5)
        self.ui.table_room_list.setHorizontalHeaderLabels([
            "객실번호", "객실타입", "객실층", "평균 객단가", "객실상태"
        ])
        self.ui.table_room_list.setRowCount(len(rooms))

        for row, room in enumerate(rooms):
            for col, value in enumerate(room):
                item = QTableWidgetItem(str(value))
                item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                self.ui.table_room_list.setItem(row, col, item)

        self.ui.table_room_list.resizeColumnsToContents()
        self.load_dashboard()

    def show_room_detail(self, row, column):
        # 객실 상세정보 출력
        self.ui.edit_room_number.setText(self.ui.table_room_list.item(row, 0).text())
        self.ui.edit_room_type.setText(self.ui.table_room_list.item(row, 1).text())
        self.ui.edit_room_floor.setText(self.ui.table_room_list.item(row, 2).text())
        self.ui.edit_room_avg_price.setText(self.ui.table_room_list.item(row, 3).text())

        # 수정 불가
        self.ui.edit_room_number.setReadOnly(True)
        self.ui.edit_room_type.setReadOnly(True)

        # 수정 가능
        self.ui.edit_room_floor.setReadOnly(False)
        self.ui.edit_room_avg_price.setReadOnly(False)

    def update_room(self):
        # 객실 정보 수정
        room_number = self.ui.edit_room_number.text()
        floor = self.ui.edit_room_floor.text()
        avg_price = self.ui.edit_room_avg_price.text()

        if room_number == "":
            QMessageBox.warning(self, "수정 오류", "수정할 객실을 먼저 선택해주세요.")
            return

        self.room_model.update_room(room_number, floor, avg_price)
        QMessageBox.information(self, "수정 완료", "객실 정보가 수정되었습니다.")
        self.search_room()
        self.load_dashboard()
        self.refresh_upgrade()

    def change_room_status(self):
        # 현재 선택된 테이블 행 가져오기
        selected_row = self.ui.table_room_list.currentRow()

        if selected_row < 0:
            QMessageBox.warning(self, "상태 변경 오류", "상태 변경할 객실을 먼저 선택해주세요.")
            return

        room_number_item = self.ui.table_room_list.item(selected_row, 0)

        if room_number_item is None:
            QMessageBox.warning(self, "상태 변경 오류", "객실번호를 가져올 수 없습니다.")
            return

        room_number = room_number_item.text()

        status_list = ["VC", "VD", "OC", "OOO"]

        dialog = QInputDialog(self)
        dialog.setWindowTitle("객실 상태 변경")
        dialog.setLabelText(f"{room_number}호의 변경할 객실 상태를 선택하세요.")
        dialog.setComboBoxItems(status_list)
        dialog.setComboBoxEditable(False)
        dialog.setStyleSheet("""
            QDialog {
                background-color: #F8F4EE;
            }
            QLabel {
                color: #5A3218;
                font-size: 11pt;
                font-weight: bold;
            }
            QComboBox {
                background-color: #FFFFFF;
                border: 1px solid #C8A57E;
                border-radius: 8px;
                padding-left: 8px;
                height: 32px;
                color: #3B2415;
                font-size: 10pt;
            }
            QComboBox:focus {
                border: 2px solid #8B5A2B;
            }
            QPushButton {
                background-color: #8B5A2B;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 8px 18px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #6B3F1D;
            }
            QPushButton:pressed {
                background-color: #4A2A12;
            }
        """)

        if dialog.exec():
            selected_status = dialog.textValue()
            self.room_model.change_room_status(room_number, selected_status)

            QMessageBox.information(
                self,
                "상태 변경 완료",
                f"{room_number}호 객실 상태가 {selected_status}(으)로 변경되었습니다."
            )

            self.search_room()
            self.load_dashboard()
            self.refresh_upgrade()

    def open_room_popup(self):
        # staff 계정은 객실 등록 권한이 없으므로 경고창 표시
        if self.login_role == "staff":
            self.show_permission_warning()
            return

        self.room_popup = AddRoomWindow(self)
        self.room_popup.show()

    # =========================
    # 업그레이드 추천
    # =========================

    def refresh_upgrade(self):
        # 현재 콤보박스 선택값으로 업그레이드 추천 목록 조회
        filter_text = self.ui.combo_upgrade_filter.currentText()
        if filter_text == "":
            filter_text = "Total"

        upgrade_list = self.upgrade_model.get_upgrade_candidates(filter_text)

        self.ui.table_upgrade_list.setColumnCount(12)
        self.ui.table_upgrade_list.setHorizontalHeaderLabels([
            "예약번호",
            "고객명",
            "현재타입",
            "추천타입",
            "추천객실",
            "층",
            "추천객단가",
            "예약금액",
            "숙박일수",
            "방문횟수",
            "점수",
            "추천사유"
        ])

        self.ui.table_upgrade_list.setRowCount(len(upgrade_list))

        for row, upgrade in enumerate(upgrade_list):
            for col, value in enumerate(upgrade):
                item = QTableWidgetItem(str(value))
                item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                self.ui.table_upgrade_list.setItem(row, col, item)

        self.ui.table_upgrade_list.resizeColumnsToContents()

    def calculate_upgrade(self):
        # 추천 계산 버튼을 누르면 목록을 다시 조회하고 결과 수 안내
        self.refresh_upgrade()

        row_count = self.ui.table_upgrade_list.rowCount()

        QMessageBox.information(
            self,
            "업그레이드 추천",
            f"업그레이드 추천 대상 {row_count}건을 조회했습니다."
        )

    def show_upgrade_detail(self, row, column):
        # 업그레이드 추천 상세정보 출력
        customer_name = self.ui.table_upgrade_list.item(row, 1).text()
        current_room_type = self.ui.table_upgrade_list.item(row, 2).text()
        recommend_room_type = self.ui.table_upgrade_list.item(row, 3).text()
        recommend_room_number = self.ui.table_upgrade_list.item(row, 4).text()
        recommend_floor = self.ui.table_upgrade_list.item(row, 5).text()
        recommend_price = self.ui.table_upgrade_list.item(row, 6).text()
        reason = self.ui.table_upgrade_list.item(row, 11).text()

        self.ui.edit_upgrade_customer_name.setText(customer_name)
        self.ui.edit_upgrade_room_type.setText(
            f"{current_room_type} → {recommend_room_type} / {recommend_room_number}호"
        )
        self.ui.edit_upgrade_room_floor.setText(recommend_floor)
        self.ui.edit_upgrade_avg_price.setText(recommend_price)
        self.ui.edit_upgrade_reason.setText(reason)

        self.ui.edit_upgrade_customer_name.setReadOnly(True)
        self.ui.edit_upgrade_room_type.setReadOnly(True)
        self.ui.edit_upgrade_room_floor.setReadOnly(True)
        self.ui.edit_upgrade_avg_price.setReadOnly(True)
        self.ui.edit_upgrade_reason.setReadOnly(True)

    # =========================
    # 계정정보
    # =========================

    def setup_profile_tab(self):
        # 계정정보 탭은 기존 main_view.py 화면을 그대로 사용하고,
        # 부족한 비밀번호 확인 입력칸과 권한 콤보박스만 코드로 추가한다.

        # 아이디 / 사원번호는 현재 로그인 계정 기준이므로 수정 불가
        self.ui.edit_profile_employee_id.setReadOnly(True)
        self.ui.edit_profile_login_id.setReadOnly(True)

        # 기존 권한 입력칸은 숨기고 콤보박스로 대체
        self.ui.edit_profile_role.hide()

        # 권한 콤보박스가 없을 때만 생성
        if not hasattr(self, "combo_profile_role"):
            self.combo_profile_role = QComboBox(self.ui.frame_profile_detail)
            self.combo_profile_role.setGeometry(210, 410, 300, 35)
            self.combo_profile_role.addItems(["admin", "staff"])
            self.combo_profile_role.setStyleSheet("""
                QComboBox {
                    background-color: white;
                    border: 1px solid #C8A57E;
                    border-radius: 8px;
                    padding-left: 10px;
                    font-size: 11pt;
                    color: #3B2415;
                }
            """)
            self.combo_profile_role.show()

        # 비밀번호 확인 라벨이 없을 때만 생성
        if not hasattr(self, "lbl_profile_password_check"):
            self.lbl_profile_password_check = QLabel("비밀번호 확인", self.ui.frame_profile_detail)
            self.lbl_profile_password_check.setGeometry(45, 455, 130, 30)
            self.lbl_profile_password_check.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
            self.lbl_profile_password_check.setStyleSheet("""
                QLabel {
                    color: #6B3F1D;
                    font-size: 15pt;
                    font-weight: bold;
                    border: none;
                }
            """)
            self.lbl_profile_password_check.show()

        # 비밀번호 확인 입력칸이 없을 때만 생성
        if not hasattr(self, "edit_profile_password_check"):
            self.edit_profile_password_check = QLineEdit(self.ui.frame_profile_detail)
            self.edit_profile_password_check.setGeometry(210, 455, 300, 35)
            self.edit_profile_password_check.setStyleSheet("""
                QLineEdit {
                    background-color: white;
                    border: 1px solid #C8A57E;
                    border-radius: 8px;
                    padding-left: 10px;
                    font-size: 11pt;
                    color: #3B2415;
                }
            """)
            self.edit_profile_password_check.show()

        # 계정정보 탭에서는 비밀번호가 ****로 보이지 않게 설정
        self.ui.edit_profile_password.setEchoMode(QLineEdit.EchoMode.Normal)
        self.edit_profile_password_check.setEchoMode(QLineEdit.EchoMode.Normal)

        # 버튼 위치를 비밀번호 확인 입력칸 아래로 이동
        self.ui.btn_profile_update.setGeometry(210, 520, 140, 45)
        self.ui.btn_profile_delete.setGeometry(370, 520, 140, 45)

    def load_profile_info(self):
        # 현재 로그인한 계정 정보만 조회해서 계정정보 탭에 표시
        user = self.user_model.get_user_by_id(self.login_user_id)

        if user is None:
            QMessageBox.warning(self, "계정정보 오류", "계정 정보를 불러올 수 없습니다.")
            return

        self.ui.edit_profile_employee_id.setText(str(user[0]))
        self.ui.edit_profile_login_id.setText(str(user[1]))
        self.ui.edit_profile_password.setText(str(user[2]))
        self.edit_profile_password_check.setText(str(user[2]))
        self.ui.edit_profile_name.setText(str(user[3]))
        self.ui.edit_profile_phone.setText(str(user[4]))
        self.ui.edit_profile_email.setText(str(user[5]))
        self.combo_profile_role.setCurrentText(str(user[6]))

        # staff는 권한 변경 불가
        if self.login_role == "staff":
            self.combo_profile_role.setEnabled(False)
        else:
            self.combo_profile_role.setEnabled(True)

    def update_profile(self):
        # 현재 로그인한 계정 정보만 수정
        password = self.ui.edit_profile_password.text()
        password_check = self.edit_profile_password_check.text()
        name = self.ui.edit_profile_name.text()
        phone = self.ui.edit_profile_phone.text()
        email = self.ui.edit_profile_email.text()
        role = self.combo_profile_role.currentText()

        if password == "" or password_check == "":
            QMessageBox.warning(self, "입력 오류", "비밀번호를 입력해주세요.")
            return

        if password != password_check:
            QMessageBox.warning(self, "입력 오류", "비밀번호가 일치하지 않습니다.")
            return

        if name == "":
            QMessageBox.warning(self, "입력 오류", "이름을 입력해주세요.")
            return

        # staff 계정은 권한을 바꿀 수 없도록 기존 권한 유지
        if self.login_role == "staff":
            role = self.login_role

        self.user_model.update_user(
            self.login_user_id,
            password,
            name,
            phone,
            email,
            role
        )

        # 로그인 중인 정보도 최신 값으로 갱신
        self.login_name = name
        self.login_phone = phone
        self.login_email = email
        self.login_role = role

        QMessageBox.information(self, "수정 완료", "계정 정보가 수정되었습니다.")

        self.load_profile_info()

    def delete_profile(self):
        # staff 계정은 계정 삭제 권한이 없음
        if self.login_role == "staff":
            self.show_permission_warning()
            return

        QMessageBox.information(self, "계정정보", "계정 삭제 기능은 추후 구현 예정입니다.")

# window/addroom_window.py

from PySide6.QtWidgets import QDialog, QMessageBox

from view.addroom_view import Ui_addroom
from model.room_model import RoomModel


class AddRoomWindow(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)

        # 객실 등록 UI 연결
        self.ui = Ui_addroom()
        self.ui.setupUi(self)

        # 객실 모델 연결
        self.room_model = RoomModel()

        # 저장 후 메인 화면 새로고침을 위해 부모 저장
        self.parent_window = parent

        # 객실 타입 콤보박스 초기화
        self.room_type_list = []
        self.load_room_types()

        # 객실 타입 변경 시 침대 구성, 객단가 자동 변경
        self.ui.comboBox.currentIndexChanged.connect(self.change_room_type)

        # 등록 버튼 연결
        self.ui.pushButton.clicked.connect(self.save_room)

    def load_room_types(self):
        # 객실 타입 콤보박스 데이터 넣기
        self.ui.comboBox.clear()

        self.room_type_list = self.room_model.get_room_types()

        for room_type in self.room_type_list:
            room_type_code = room_type[0]
            room_type_name = room_type[1]

            self.ui.comboBox.addItem(room_type_name, room_type_code)

        # 첫 번째 객실 타입 정보 자동 출력
        self.change_room_type()

    def change_room_type(self):
        # 객실 타입 변경 시 침대 구성 / 객단가 자동 표시
        index = self.ui.comboBox.currentIndex()

        if index < 0:
            return

        room_type = self.room_type_list[index]

        bed_info = room_type[2]
        base_price = room_type[3]

        self.ui.lineEdit_2.setText(str(bed_info))
        self.ui.lineEdit_3.setText(str(base_price))

    def save_room(self):
        # 객실번호 가져오기
        room_number = self.ui.lineEdit.text()

        # 선택한 객실타입 코드 가져오기
        room_type_code = self.ui.comboBox.currentData()

        # 평균 객단가 가져오기
        avg_price = self.ui.lineEdit_3.text()

        # 객실번호가 비어있을 때
        if room_number == "":
            QMessageBox.warning(
                self, "입력 오류", "객실번호를 입력해주세요.")
            return

        # 객실타입이 선택되지 않았을 때
        if room_type_code is None:
            QMessageBox.warning(
                self, "입력 오류", "객실타입을 선택해주세요.")
            return

        # 객단가 숫자 검사
        try:
            avg_price = int(avg_price)
        except ValueError:
            QMessageBox.warning(
                self, "입력 오류", "객단가는 숫자로 입력해주세요.")
            return

        # DB에 객실 등록
        result = self.room_model.insert_room(
            room_number, room_type_code, avg_price)

        # 이미 등록된 객실번호일 때
        if result == False:
            QMessageBox.warning(
                self, "등록 실패", "이미 등록된 객실번호입니다.")
            return

        QMessageBox.information(
            self, "등록 완료", "객실 정보가 등록되었습니다.")

        # 메인 객실 목록 새로고침
        if self.parent_window is not None:
            self.parent_window.search_room()
            self.parent_window.load_dashboard()

        self.close()
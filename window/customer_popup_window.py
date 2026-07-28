# window/customer_popup_window.py

from PySide6.QtWidgets import QDialog, QMessageBox

from view.profile_view import Ui_profile
from model.customer_model import CustomerModel


class CustomerPopupWindow(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)

        # 고객 등록 UI 연결
        self.ui = Ui_profile()
        self.ui.setupUi(self)

        # 고객 모델 연결
        self.customer_model = CustomerModel()

        # 저장 후 메인 화면 새로고침을 위해 부모 저장
        self.parent_window = parent

        # 등록 버튼 연결
        self.ui.pushButton.clicked.connect(self.save_customer)

        # 닫기 버튼 연결
        self.ui.pushButton_2.clicked.connect(self.close)

    def save_customer(self):
        # 입력값 가져오기
        customer_name = self.ui.lineEdit.text()
        phone = self.ui.lineEdit_2.text()
        email = self.ui.lineEdit_3.text()

        # 빈칸 검사
        if customer_name == "" or phone == "":
            QMessageBox.warning(self, "입력 오류", "고객명과 연락처는 필수 입력입니다.")
            return

        # DB 저장
        self.customer_model.insert_customer(customer_name, phone, email)

        QMessageBox.information(self, "등록 완료", "고객 정보가 등록되었습니다.")

        # 메인 고객 목록 새로고침
        if self.parent_window is not None:
            self.parent_window.search_customer()

        self.close()

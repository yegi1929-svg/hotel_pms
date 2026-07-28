
from PySide6.QtWidgets import QMainWindow, QMessageBox, QApplication, QLineEdit

from view.login_view import ui_login
from model.logindate import loginmodel
from window.main_window import MainWindow


class Ui_loginWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        # UI 적용
        self.ui = ui_login()
        self.ui.setupUi(self)
        # 로그인 화면 비밀번호 입력창을 *** 표시로 변경
        self.ui.password.setEchoMode(QLineEdit.EchoMode.Password)

        # 모델 생성
        self.login_model = loginmodel()

        # 버튼 연결
        self.ui.login_2.clicked.connect(self.login)
        self.ui.exid.clicked.connect(self.exit_program)

    # 로그인 함수
    def login(self):

        user_id = self.ui.id.text()
        user_pw = self.ui.password.text()

        result = self.login_model.check_login(
            user_id,
            user_pw
        )

        if result:
            QMessageBox.information(
                self, "로그인 성공", "로그인에 성공하였습니다.")

            self.main_window = MainWindow(result)
            self.main_window.show()
            self.close()

        else:
            QMessageBox.warning(
                self, "로그인 실패", "아이디 또는 비밀번호가 올바르지 않습니다.")

            self.ui.id.clear()
            self.ui.password.clear()
            self.ui.id.setFocus()

    # 종료 함수
    def exit_program(self):
        QApplication.quit()
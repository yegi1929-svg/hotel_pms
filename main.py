# main.py 실행 파일

import sys
from PySide6.QtWidgets import QApplication

# 로그인 창 로직 파일 불러오기
from window.login_window import Ui_loginWindow


if __name__ == "__main__":
    # PySide6 프로그램 실행을 위한 QApplication 생성
    app = QApplication(sys.argv)

    # 로그인 창 생성
    window = Ui_loginWindow()

    # 로그인 창 화면에 표시
    window.show()

    # 프로그램 실행 유지
    sys.exit(app.exec())
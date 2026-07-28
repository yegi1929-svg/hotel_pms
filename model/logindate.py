# model/login_model.py

from model.db_model import DBModel


class loginmodel:

    def check_login(self, login_id, password):
        # MySQL 연결
        conn = DBModel().connect()
        cursor = conn.cursor()

        # users 테이블에서 아이디/비밀번호 확인
        sql = """
        SELECT
            user_id,
            login_id,
            password,
            name,
            phone,
            email,
            role
        FROM users
        WHERE login_id = %s
        AND password = %s
        """

        cursor.execute(
            sql,
            (
                login_id,
                password
            )
        )

        # 일치하는 계정 1개 가져오기
        result = cursor.fetchone()

        # DB 연결 종료
        conn.close()

        # 로그인 성공 시 계정 정보 반환
        # 로그인 실패 시 None 반환
        return result
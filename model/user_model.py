# model/user_model.py

from model.db_model import DBModel


class UserModel:

    def get_user_by_id(self, user_id):
        conn = DBModel().connect()
        cursor = conn.cursor()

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
        WHERE user_id = %s
        """

        cursor.execute(sql, (user_id,))
        result = cursor.fetchone()

        conn.close()
        return result

    def update_user(self, user_id, password, name, phone, email, role):
        conn = DBModel().connect()
        cursor = conn.cursor()

        sql = """
        UPDATE users
        SET
            password = %s,
            name = %s,
            phone = %s,
            email = %s,
            role = %s
        WHERE user_id = %s
        """

        cursor.execute(
            sql,
            (password, name, phone, email, role, user_id)
        )

        conn.commit()
        conn.close()

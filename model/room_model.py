# model/room_model.py

from model.db_model import DBModel


class RoomModel:

    def get_all_rooms(self):
        # 객실 전체 조회
        conn = DBModel().connect()
        cursor = conn.cursor()

        sql = """
        SELECT
            r.room_number,
            rt.room_type_name,
            r.floor,
            r.avg_price,
            r.room_status
        FROM rooms r
        JOIN room_types rt
            ON r.room_type_code = rt.room_type_code
        ORDER BY r.room_number
        """

        cursor.execute(sql)
        result = cursor.fetchall()
        conn.close()
        return result

    def search_rooms(self, keyword):
        # 객실번호, 객실타입, 층수, 상태 기준 검색
        conn = DBModel().connect()
        cursor = conn.cursor()

        sql = """
        SELECT
            r.room_number,
            rt.room_type_name,
            r.floor,
            r.avg_price,
            r.room_status
        FROM rooms r
        JOIN room_types rt
            ON r.room_type_code = rt.room_type_code
        WHERE
            CAST(r.room_number AS CHAR) LIKE %s
            OR rt.room_type_name LIKE %s
            OR CAST(r.floor AS CHAR) LIKE %s
            OR r.room_status LIKE %s
        ORDER BY r.room_number
        """

        search_word = f"%{keyword}%"
        cursor.execute(sql, (search_word, search_word, search_word, search_word))
        result = cursor.fetchall()
        conn.close()
        return result

    def get_room_types(self):
        # 객실 타입 조회
        conn = DBModel().connect()
        cursor = conn.cursor()

        sql = """
        SELECT
            room_type_code,
            room_type_name,
            bed_info,
            base_price
        FROM room_types
        ORDER BY base_price
        """

        cursor.execute(sql)
        result = cursor.fetchall()
        conn.close()
        return result

    def insert_room(self, room_number, room_type_code, avg_price):
        # 객실 등록
        conn = DBModel().connect()
        cursor = conn.cursor()

        check_sql = """
        SELECT COUNT(*)
        FROM rooms
        WHERE room_number = %s
        """

        cursor.execute(check_sql, (room_number,))
        count = cursor.fetchone()[0]

        if count > 0:
            conn.close()
            return False

        floor = int(str(room_number)[0])

        sql = """
        INSERT INTO rooms (
            room_number,
            floor,
            room_type_code,
            room_status,
            avg_price
        )
        VALUES (%s,%s,%s,'VC',%s)
        """

        cursor.execute(sql, (room_number, floor, room_type_code, avg_price))
        conn.commit()
        conn.close()
        return True

    def update_room(self, room_number, floor, avg_price):
        # 객실 수정
        conn = DBModel().connect()
        cursor = conn.cursor()

        sql = """
        UPDATE rooms
        SET
            floor = %s,
            avg_price = %s
        WHERE room_number = %s
        """

        cursor.execute(sql, (floor, avg_price, room_number))
        conn.commit()
        conn.close()

    def change_room_status(self, room_number, status):
        # 객실 상태 변경
        conn = DBModel().connect()
        cursor = conn.cursor()

        sql = """
        UPDATE rooms
        SET room_status = %s
        WHERE room_number = %s
        """

        cursor.execute(sql, (status, room_number))
        conn.commit()
        conn.close()

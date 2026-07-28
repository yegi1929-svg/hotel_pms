# model/dashboard_model.py

from model.db_model import DBModel


class DashboardModel:

    def get_today_status(self):
        # 메인화면 오늘 현황 조회
        conn = DBModel().connect()
        cursor = conn.cursor()

        sql = """
        SELECT
            (SELECT COUNT(*)
             FROM rooms
             WHERE room_status = 'VC') AS available_rooms,

            (SELECT COUNT(*)
             FROM bookings
             WHERE checkin_date = CURDATE()
             AND booking_status != 'cancelled') AS checkin_count,

            (SELECT COUNT(*)
             FROM bookings
             WHERE checkout_date = CURDATE()
             AND booking_status != 'cancelled') AS checkout_count,

            (SELECT COUNT(*)
             FROM bookings
             WHERE checkin_date = CURDATE()
             AND nights >= 3
             AND total_price >= 300000
             AND booking_status != 'cancelled') AS upgrade_count
        """

        cursor.execute(sql)
        result = cursor.fetchone()

        conn.close()
        return result

    def get_room_status_count(self):
        # 객실 상태별 개수 조회
        conn = DBModel().connect()
        cursor = conn.cursor()

        sql = """
        SELECT
            SUM(CASE WHEN room_status = 'OOO' THEN 1 ELSE 0 END),
            SUM(CASE WHEN room_status = 'VC' THEN 1 ELSE 0 END),
            SUM(CASE WHEN room_status = 'VD' THEN 1 ELSE 0 END),
            SUM(CASE WHEN room_status = 'OC' THEN 1 ELSE 0 END),
            COUNT(*)
        FROM rooms
        """

        cursor.execute(sql)
        result = cursor.fetchone()

        conn.close()
        return result
# model/booking_model.py

from model.db_model import DBModel


class BookingModel:

    def get_all_bookings(self):
        # 예약 전체 조회
        conn = DBModel().connect()
        cursor = conn.cursor()

        sql = """
        SELECT
            b.booking_id,
            b.customer_id,
            c.customer_name,
            c.phone,
            b.room_type_code,
            b.checkin_date,
            b.checkout_date,
            b.nights,
            c.email,
            b.total_price,
            b.memo,
            b.booking_status
        FROM bookings b
        JOIN customers c
            ON b.customer_id = c.customer_id
        ORDER BY b.booking_id
        """

        cursor.execute(sql)
        result = cursor.fetchall()
        conn.close()
        return result

    def search_bookings(self, keyword):
        # 예약번호, 고객명, 연락처, 이메일, 객실타입 기준 검색
        conn = DBModel().connect()
        cursor = conn.cursor()

        sql = """
        SELECT
            b.booking_id,
            b.customer_id,
            c.customer_name,
            c.phone,
            b.room_type_code,
            b.checkin_date,
            b.checkout_date,
            b.nights,
            c.email,
            b.total_price,
            b.memo,
            b.booking_status
        FROM bookings b
        JOIN customers c
            ON b.customer_id = c.customer_id
        WHERE
            CAST(b.booking_id AS CHAR) LIKE %s
            OR CAST(b.customer_id AS CHAR) LIKE %s
            OR c.customer_name LIKE %s
            OR c.phone LIKE %s
            OR c.email LIKE %s
            OR b.room_type_code LIKE %s
        ORDER BY b.booking_id
        """

        search_word = f"%{keyword}%"
        cursor.execute(
            sql,
            (search_word, search_word, search_word, search_word, search_word, search_word)
        )
        result = cursor.fetchall()
        conn.close()
        return result

    def get_room_types(self):
        # 예약 상세 콤보박스에 넣을 객실타입 조회
        conn = DBModel().connect()
        cursor = conn.cursor()

        sql = """
        SELECT
            room_type_code,
            room_type_name,
            base_price,
            standard_people
        FROM room_types
        ORDER BY base_price
        """

        cursor.execute(sql)
        result = cursor.fetchall()
        conn.close()
        return result

    def insert_booking(
        self,
        customer_id,
        room_type_code,
        checkin_date,
        checkout_date,
        nights,
        memo,
        total_price
    ):
        # 예약 등록
        conn = DBModel().connect()
        cursor = conn.cursor()

        room_sql = """
        SELECT
            r.room_number,
            rt.standard_people
        FROM rooms r
        JOIN room_types rt
            ON r.room_type_code = rt.room_type_code
        WHERE r.room_type_code = %s
        ORDER BY r.room_number
        LIMIT 1
        """

        cursor.execute(room_sql, (room_type_code,))
        room_data = cursor.fetchone()

        if room_data is None:
            conn.close()
            raise Exception("해당 객실 타입의 객실이 없습니다.")

        room_number = room_data[0]
        adult_count = int(room_data[1])

        insert_sql = """
        INSERT INTO bookings (
            customer_id,
            room_number,
            room_type_code,
            checkin_date,
            checkout_date,
            nights,
            adult_count,
            total_price,
            booking_status,
            memo
        )
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,'reserved',%s)
        """

        cursor.execute(
            insert_sql,
            (
                customer_id,
                room_number,
                room_type_code,
                checkin_date,
                checkout_date,
                nights,
                adult_count,
                total_price,
                memo
            )
        )

        conn.commit()
        conn.close()

    def update_booking(
        self,
        booking_id,
        customer_name,
        phone,
        email,
        room_type_code,
        checkin_date,
        checkout_date,
        nights,
        total_price,
        memo
    ):
        # 예약 상세 수정
        # 예약금액, 체크인/체크아웃 날짜, 숙박일수까지 같이 DB에 반영
        conn = DBModel().connect()
        cursor = conn.cursor()

        # 변경된 객실타입에 맞는 객실번호 조회
        room_sql = """
        SELECT room_number
        FROM rooms
        WHERE room_type_code = %s
        ORDER BY room_number
        LIMIT 1
        """

        cursor.execute(room_sql, (room_type_code,))
        room_data = cursor.fetchone()

        if room_data is None:
            conn.close()
            raise Exception("해당 객실타입의 객실이 없습니다.")

        room_number = room_data[0]

        sql = """
        UPDATE customers c
        JOIN bookings b
            ON c.customer_id = b.customer_id
        SET
            c.customer_name = %s,
            c.phone = %s,
            c.email = %s,
            b.room_number = %s,
            b.room_type_code = %s,
            b.checkin_date = %s,
            b.checkout_date = %s,
            b.nights = %s,
            b.total_price = %s,
            b.memo = %s
        WHERE b.booking_id = %s
        """

        cursor.execute(
            sql,
            (
                customer_name,
                phone,
                email,
                room_number,
                room_type_code,
                checkin_date,
                checkout_date,
                nights,
                total_price,
                memo,
                booking_id
            )
        )

        conn.commit()
        conn.close()

    def cancel_booking(self, booking_id):
        # 예약 취소
        conn = DBModel().connect()
        cursor = conn.cursor()

        sql = """
        UPDATE bookings
        SET booking_status = 'cancelled'
        WHERE booking_id = %s
        """

        cursor.execute(sql, (booking_id,))
        conn.commit()
        conn.close()

    def delete_booking(self, booking_id):
        # 예약 삭제
        conn = DBModel().connect()
        cursor = conn.cursor()

        sql = """
        DELETE FROM bookings
        WHERE booking_id = %s
        """

        cursor.execute(sql, (booking_id,))
        conn.commit()
        conn.close()

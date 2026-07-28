# model/upgrade_model.py

from model.db_model import DBModel


class UpgradeModel:

    def get_upgrade_candidates(self, filter_text="Total"):
        # 업그레이드 추천 대상 조회
        # 기준:
        # 1. 체크인 날짜가 오늘인 예약만 조회
        # 2. 취소되지 않은 예약만 조회
        # 3. 현재 예약 객실보다 높은 등급의 VC 객실만 추천
        # 4. 예약 1건당 추천 객실 1개만 출력
        # 5. 가능한 상위 객실 중 가장 낮은 단계 / 가장 작은 객실번호를 우선 추천
        conn = DBModel().connect()
        cursor = conn.cursor()

        sql = """
        SELECT
            result.booking_id,
            result.customer_name,
            result.current_room_type,
            result.recommend_room_type,
            result.recommend_room_number,
            result.recommend_floor,
            result.recommend_price,
            result.total_price,
            result.nights,
            result.visit_count,
            result.upgrade_score,
            result.reason
        FROM (
            SELECT
                b.booking_id,
                c.customer_name,
                b.room_type_code AS current_room_type,
                up.room_type_code AS recommend_room_type,
                up.room_number AS recommend_room_number,
                up.floor AS recommend_floor,
                up.avg_price AS recommend_price,
                IFNULL(b.total_price, 0) AS total_price,
                IFNULL(b.nights, 0) AS nights,
                IFNULL(vc.visit_count, 0) AS visit_count,
                (
                    10 +
                    CASE WHEN IFNULL(b.total_price, 0) >= 300000 THEN 30 ELSE 0 END +
                    CASE WHEN IFNULL(b.nights, 0) >= 3 THEN 25 ELSE 0 END +
                    CASE WHEN IFNULL(vc.visit_count, 0) >= 5 THEN 30 ELSE 0 END
                ) AS upgrade_score,
                CONCAT(
                    '오늘 체크인 / ',
                    CASE WHEN IFNULL(b.total_price, 0) >= 300000 THEN '고액 예약 / ' ELSE '' END,
                    CASE WHEN IFNULL(b.nights, 0) >= 3 THEN '장기 투숙 / ' ELSE '' END,
                    CASE WHEN IFNULL(vc.visit_count, 0) >= 5 THEN '재방문 고객 / ' ELSE '' END,
                    '상위 객실 여유 있음'
                ) AS reason,
                ROW_NUMBER() OVER (
                    PARTITION BY b.booking_id
                    ORDER BY up.base_price ASC, up.room_number ASC
                ) AS row_num
            FROM bookings b
            JOIN customers c
                ON b.customer_id = c.customer_id
            JOIN room_types current_rt
                ON b.room_type_code = current_rt.room_type_code
            JOIN (
                SELECT
                    r.room_number,
                    r.floor,
                    r.avg_price,
                    r.room_type_code,
                    rt.base_price
                FROM rooms r
                JOIN room_types rt
                    ON r.room_type_code = rt.room_type_code
                WHERE r.room_status = 'VC'
            ) up
                ON up.base_price > current_rt.base_price
            LEFT JOIN (
                SELECT
                    customer_id,
                    COUNT(*) AS visit_count
                FROM bookings
                WHERE
                    checkout_date <= CURDATE()
                    AND booking_status <> 'cancelled'
                GROUP BY customer_id
            ) vc
                ON vc.customer_id = b.customer_id
            WHERE
                b.booking_status <> 'cancelled'
                AND b.checkin_date = CURDATE()
                AND NOT EXISTS (
                    SELECT 1
                    FROM bookings b2
                    WHERE
                        b2.room_number = up.room_number
                        AND b2.booking_status <> 'cancelled'
                        AND b2.checkin_date < b.checkout_date
                        AND b2.checkout_date > b.checkin_date
                )
        ) result
        WHERE result.row_num = 1
        ORDER BY result.upgrade_score DESC, result.total_price DESC
        """

        cursor.execute(sql)
        result = cursor.fetchall()
        conn.close()

        # 콤보박스 필터 적용
        if filter_text == "High rate":
            result = [row for row in result if int(row[7]) >= 300000]
        elif filter_text == "long term":
            result = [row for row in result if int(row[8]) >= 3]
        elif filter_text == "visit count":
            result = [row for row in result if int(row[9]) >= 5]
        elif filter_text == "early booking":
            # 현재 추천 기준은 오늘 체크인 예약만 조회하므로 전체 유지
            result = list(result)

        return result

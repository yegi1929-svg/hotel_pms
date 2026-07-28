# model/customer_model.py

from model.db_model import DBModel


class CustomerModel:

    def get_all_customers(self):
        conn = DBModel().connect()
        cursor = conn.cursor()

        sql = """
        SELECT
            c.customer_id,
            c.customer_name,
            c.phone,
            c.email,
            MAX(
                CASE
                    WHEN b.checkout_date <= CURDATE()
                    THEN b.checkout_date
                END
            ) AS last_visit_date,
            COUNT(b.booking_id) AS visit_count
        FROM customers c
        LEFT JOIN bookings b
            ON c.customer_id = b.customer_id
        GROUP BY
            c.customer_id,
            c.customer_name,
            c.phone,
            c.email
        ORDER BY c.customer_id
        """

        cursor.execute(sql)
        result = cursor.fetchall()
        conn.close()
        return result

    def search_customers(self, keyword):
        conn = DBModel().connect()
        cursor = conn.cursor()

        sql = """
        SELECT
            c.customer_id,
            c.customer_name,
            c.phone,
            c.email,
            MAX(
                CASE
                    WHEN b.checkout_date <= CURDATE()
                    THEN b.checkout_date
                END
            ) AS last_visit_date,
            COUNT(b.booking_id) AS visit_count
        FROM customers c
        LEFT JOIN bookings b
            ON c.customer_id = b.customer_id
        WHERE
            c.customer_name LIKE %s
            OR c.phone LIKE %s
            OR c.email LIKE %s
        GROUP BY
            c.customer_id,
            c.customer_name,
            c.phone,
            c.email
        ORDER BY c.customer_id
        """

        search_word = f"%{keyword}%"
        cursor.execute(sql, (search_word, search_word, search_word))
        result = cursor.fetchall()
        conn.close()
        return result

    def get_customer_by_id(self, customer_id):
        conn = DBModel().connect()
        cursor = conn.cursor()

        sql = """
        SELECT
            customer_id,
            customer_name,
            phone,
            email
        FROM customers
        WHERE customer_id = %s
        """

        cursor.execute(sql, (customer_id,))
        result = cursor.fetchone()
        conn.close()
        return result

    def insert_customer(self, customer_name, phone, email):
        conn = DBModel().connect()
        cursor = conn.cursor()

        sql = """
        INSERT INTO customers (
            customer_name,
            phone,
            email,
            last_visit_date,
            visit_count
        )
        VALUES (%s, %s, %s, NULL, 0)
        """

        cursor.execute(sql, (customer_name, phone, email))
        conn.commit()
        conn.close()

    def update_customer(self, customer_id, customer_name, phone, email):
        conn = DBModel().connect()
        cursor = conn.cursor()

        sql = """
        UPDATE customers
        SET
            customer_name = %s,
            phone = %s,
            email = %s
        WHERE customer_id = %s
        """

        cursor.execute(sql, (customer_name, phone, email, customer_id))
        conn.commit()
        conn.close()

    def delete_customer(self, customer_id):
        conn = DBModel().connect()
        cursor = conn.cursor()

        sql = """
        DELETE FROM customers
        WHERE customer_id = %s
        """

        cursor.execute(sql, (customer_id,))
        conn.commit()
        conn.close()

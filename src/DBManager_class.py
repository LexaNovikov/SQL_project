import os

import dotenv
import psycopg2

from src.connect_class import AeroplanesAPI

dotenv.load_dotenv()


class DBManager:
    """Класс работы с базой данных"""

    def __init__(self):
        """Метод инициализации экземпляра класса"""
        self.conn = psycopg2.connect(
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT"),
            user=os.getenv("DB_USER"),
            dbname=os.getenv("DB_NAME"),
            password=os.getenv("DB_PASSWORD"),
        )
        with self.conn as conn:
            with conn.cursor() as cur:
                cur.execute("""
                    DROP TABLE IF EXISTS planes;
                    DROP TABLE IF EXISTS countries;
                    CREATE TABLE countries (
                        name VARCHAR PRIMARY KEY
                    );
                    CREATE TABLE planes (
                        id SERIAL PRIMARY KEY,
                        callsign VARCHAR,
                        velocity FLOAT,
                        country VARCHAR REFERENCES countries(name)
                    );
                """)

    def fill_bd(self):
        """Метод заполнения базы данных"""
        with self.conn as conn:
            with conn.cursor() as cur:
                cur.execute("""
                TRUNCATE TABLE planes;
                """)
                cur.execute("""
                TRUNCATE TABLE countries;
                """)
                for name in ("Germany", "Switzerland", "Russia", "Japan", "China"):
                    cur.execute("""
                    INSERT INTO countries (name)
                    VALUES (%s);
                    """, (name,))
                cur.execute("""
                SELECT name FROM countries;
                """)
                countries = cur.fetchall()
                for country in countries:
                    for plane in AeroplanesAPI(country[0]).get_aeroplanes():
                        cur.execute(
                            """
                        INSERT INTO planes (callsign, velocity, country)
                        VALUES (%s, %s, %s)
                        """,
                            (plane.callsign, plane.velocity, country[0]),
                        )
                return

    def get_countries_and_aeroplanes_count(self):
        """Метод подсчета самолетов по странам"""
        with self.conn as conn:
            with conn.cursor() as cur:
                cur.execute("""
                SELECT c.name, COUNT(p.country)
                FROM countries AS c JOIN planes AS p 
                ON c.name = p.country GROUP BY c.name;
                """)
                return cur.fetchall()

    def get_all_aeroplanes(self):
        """Метод получения всех самолетов в воздушных пространствах выбранных стран"""
        with self.conn as conn:
            with conn.cursor() as cur:
                cur.execute("""
                SELECT * FROM planes;
                """)
                return cur.fetchall()

    def get_avg_speed(self):
        """Метод получения средней скорости всех самолетов в воздушных пространствах выбранных стран"""
        with self.conn as conn:
            with conn.cursor() as cur:
                cur.execute("""
                SELECT AVG(velocity) FROM planes;
                """)
                avg = cur.fetchone()[0]
                if avg is None:
                    return 0
                return avg

    def get_aeroplanes_with_higher_speed(self):
        """Метод получения самолетов со скоростью больше средней скорости в воздушных пространствах выбранных стран"""
        avg = self.get_avg_speed()
        with self.conn as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                SELECT * FROM planes WHERE velocity > %s;
                """,
                    (avg,),
                )
                return cur.fetchall()

    def get_aeroplanes_with_keyword(self, keyword):
        """Метод получения самолетов с ключевым словом в позывном в воздушных пространствах выбранных стран"""
        with self.conn as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                SELECT * FROM planes WHERE callsign LIKE %s;
                """,
                    (f"%{keyword}%",),
                )
                return cur.fetchall()

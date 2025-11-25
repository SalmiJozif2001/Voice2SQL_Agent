import unittest
from app.config.models import DBConfig

class TestDBConfig(unittest.TestCase):
    
    def test_sqlite_connection_string(self):
        config = DBConfig(
            db_type="sqlite",
            db_name="my_test_db"
        )
        expected = "sqlite:///my_test_db.db"
        self.assertEqual(config.get_connection_url(), expected)

    def test_postgresql_connection_string(self):
        config = DBConfig(
            db_type="postgresql",
            host="127.0.0.1",
            port=5432,
            user="admin",
            password="123",
            db_name="sales"
        )
        expected = "postgresql+psycopg2://admin:123@127.0.0.1:5432/sales"
        self.assertEqual(config.get_connection_url(), expected)

    def test_mysql_connection_string(self):
        config = DBConfig(
            db_type="mysql",
            host="localhost",
            port=3306,
            user="root",
            password="root_password",
            db_name="store"
        )
        expected = "mysql+pymysql://root:root_password@localhost:3306/store"
        self.assertEqual(config.get_connection_url(), expected)

if __name__ == '__main__':
    unittest.main()

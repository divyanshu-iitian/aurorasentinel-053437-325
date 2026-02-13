import unittest
from fastapi import FastAPI, Depends
from fastapi.testclient import TestClient

from aurorasentinel.api.routes import router as api_router
from aurorasentinel.core.engine import create_engine, get_db
from aurorasentinel.database import Base
from aurorasentinel.main import app

# Set up the test database URL
DATABASE_URL = "sqlite:///./test.db"

# Create an in-memory SQLite database for testing
app.dependency_overrides[get_db] = lambda : create_engine(DATABASE_URL, connect_args={"check_same_thread": False}).sessionmaker()

class TestAPI(unittest.TestCase):
    def setUp(self):
        self.app = app
        self.client = TestClient(self.app)

        # Create tables in the test database
        Base.metadata.create_all(bind=create_engine(DATABASE_URL))

    def tearDown(self):
        # Drop all tables from the test database after each test
        Base.metadata.drop_all(bind=create_engine(DATABASE_URL))

    def test_get_root_route(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("Welcome to AuroraSentinel", response.text)

if __name__ == "__main__":
    unittest.main()
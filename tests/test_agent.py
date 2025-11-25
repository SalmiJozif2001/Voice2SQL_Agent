import unittest
import os
from dotenv import load_dotenv
from app.ai_agent.agent import AIAgent

load_dotenv()

class TestAIAgent(unittest.TestCase):

    def setUp(self):
        self.api_key = os.getenv("OPENROUTER_API_KEY")
        if not self.api_key:
            self.skipTest("OPENROUTER_API_KEY not found in .env")

    def test_openrouter_connection(self):
        agent = AIAgent(self.api_key)

        dummy_schema = "Table users: id (int), name (text), age (int)"
        question = "Give me all users older than 25"
        db_type = "sqlite"
        model = "openai/gpt-3.5-turbo"

        sql = agent.generate_sql(question, dummy_schema, db_type, model)

        self.assertIsInstance(sql, str)
        self.assertTrue(len(sql) > 0)
        self.assertNotIn("AI Error", sql)
        self.assertIn("SELECT", sql.upper())
        self.assertIn("users", sql)

if __name__ == '__main__':
    unittest.main()

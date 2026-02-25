import os
import tempfile
import unittest

try:
    from flask_ui import create_app
except Exception as exc:  # noqa: BLE001
    create_app = None
    IMPORT_ERROR = exc
else:
    IMPORT_ERROR = None


@unittest.skipIf(create_app is None, f"Flask app unavailable: {IMPORT_ERROR}")
class FlaskUITests(unittest.TestCase):
    def setUp(self):
        self.tmpdir = tempfile.TemporaryDirectory()
        self.db_path = os.path.join(self.tmpdir.name, "test_records.db")
        self.app = create_app()
        self.app.config["TESTING"] = True
        self.app.config["DATABASE_PATH"] = self.db_path
        self.client = self.app.test_client()

    def tearDown(self):
        self.tmpdir.cleanup()

    def test_get_index(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Daily Task Record", response.data)
        self.assertIn(b"No records saved yet.", response.data)

    def test_generate_from_text_saves_record(self):
        response = self.client.post(
            "/generate",
            data={"text": "fixed bug; code review"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"- Fixed bug", response.data)
        self.assertIn(b"- Code review", response.data)
        self.assertTrue(os.path.exists(self.db_path))

        follow_up = self.client.get("/")
        self.assertIn(b"fixed bug; code review", follow_up.data)
        self.assertIn(b"text", follow_up.data)


if __name__ == "__main__":
    unittest.main()

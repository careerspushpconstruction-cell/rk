import unittest

try:
    from flask_ui import app
except Exception as exc:  # noqa: BLE001
    app = None
    IMPORT_ERROR = exc
else:
    IMPORT_ERROR = None


@unittest.skipIf(app is None, f"Flask app unavailable: {IMPORT_ERROR}")
class FlaskUITests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_get_index(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Daily Task Record", response.data)

    def test_generate_from_text(self):
        response = self.client.post(
            "/generate",
            data={"text": "fixed bug; code review"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"- Fixed bug", response.data)
        self.assertIn(b"- Code review", response.data)


if __name__ == "__main__":
    unittest.main()

import unittest

from app import app


class HomeTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_home(self):
        page = self.client.get("/").get_data(as_text=True)
        self.assertIn('hx-post="/clicked"', page)
        self.assertIn('id="response"', page)
        self.assertIn('/static/css/output.css', page)
        with self.client.get("/static/css/output.css") as css:
            self.assertIn(b".text-3xl", css.data)
            self.assertIn(b".mt-4", css.data)

    def test_button(self):
        response = self.client.post("/clicked", headers={"HX-Request": "true"})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'id="response"', response.data)
        self.assertNotIn(b"<html", response.data)

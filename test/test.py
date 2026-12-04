
import unittest
from app import app

class TestApp(unittest.TestCase):

    def setUp(self):
        app.config['TESTING'] = True
        self.tester = app.test_client()

    def test_home_page(self):
        response = self.tester.get('/')
        self.assertEqual(response.status_code, 200)

    def test_home_page_content(self):
        response = self.tester.get('/')
        self.assertIn(b'Wildlife Explorer', response.data)

    def test_animal_species(self):
        response = self.tester.get('/')
        self.assertIn(b'Bengal Tiger', response.data)
        self.assertIn(b'African Elephant', response.data)
        self.assertIn(b'Red Panda', response.data)

    def test_invalid_page(self):
        response = self.tester.get('/invalid')
        self.assertEqual(response.status_code, 404)

if __name__ == '__main__':
    unittest.main()

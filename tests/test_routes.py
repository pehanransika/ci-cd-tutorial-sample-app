
import os
import sys
import unittest
import json

sys.path.append(os.path.join(os.path.dirname(os.path.realpath(__file__)), os.pardir))

from app import app, db
from app.models import Menu

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
TEST_DB = os.path.join(BASE_DIR, 'test.db')


class BasicTests(unittest.TestCase):

    def setUp(self):
        app.config['SQLALCHEMY_DATABASE_URI'] = \
            os.environ.get('TEST_DATABASE_URL') or \
            'sqlite:///' + TEST_DB
        self.app = app.test_client()
        db.drop_all()
        db.create_all()

    def tearDown(self):
        db.session.remove()

    def test_home(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        body = json.loads(response.data)
        self.assertEqual(body['status'], 'ok')

    def test_menu_empty(self):
        response = self.app.get('/menu')
        self.assertEqual(response.status_code, 404)

    def test_menu_item(self):
        test_item = Menu(name="test")
        db.session.add(test_item)
        db.session.commit()

        response = self.app.get('/menu')
        self.assertEqual(response.status_code, 200)
        body = json.loads(response.data)
        self.assertEqual(body['today_special'], 'test')

    def test_create_menu_item(self):
        response = self.app.post(
            '/menu',
            json={'name': 'Chicken Rice'}
        )
        self.assertEqual(response.status_code, 201)
        body = json.loads(response.data)
        self.assertEqual(body['name'], 'Chicken Rice')

    def test_create_menu_item_missing_name(self):
        response = self.app.post('/menu', json={})
        self.assertEqual(response.status_code, 400)

    def test_create_menu_item_invalid_json(self):
        response = self.app.post(
            '/menu',
            data='invalid json',
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()

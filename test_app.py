import unittest
import os
import json
import sqlite3
from app import app, init_db

class InventoryTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.db_path = 'test_inventory.db'
        import app as app_module
        app_module.DB_NAME = cls.db_path
        init_db()

    @classmethod
    def tearDownClass(cls):
        if os.path.exists(cls.db_path):
            try:
                os.remove(cls.db_path)
            except PermissionError:
                pass

    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True
        # Clear the table before each test
        import app as app_module
        with sqlite3.connect(app_module.DB_NAME) as conn:
            conn.execute('DELETE FROM products')
            conn.commit()

    def test_index(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.get_data(as_text=True))
        self.assertEqual(data['message'], 'Welcome to the Lightweight Inventory API')

    def test_create_product(self):
        response = self.app.post('/products', 
                                 data=json.dumps({'name': 'Test Product', 'quantity': 10, 'price': 9.99}),
                                 content_type='application/json')
        self.assertEqual(response.status_code, 201)
        self.assertIn('Test Product', response.get_data(as_text=True))

    def test_get_products(self):
        self.app.post('/products', 
                      data=json.dumps({'name': 'Product 1', 'quantity': 5, 'price': 10.0}),
                      content_type='application/json')
        response = self.app.get('/products')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.get_data(as_text=True))
        self.assertEqual(len(data), 1)

    def test_get_single_product(self):
        res = self.app.post('/products', 
                      data=json.dumps({'name': 'Product 1', 'quantity': 5, 'price': 10.0}),
                      content_type='application/json')
        product_id = json.loads(res.get_data(as_text=True))['id']
        
        response = self.app.get(f'/products/{product_id}')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(json.loads(response.get_data(as_text=True))['name'], 'Product 1')

    def test_update_product(self):
        res = self.app.post('/products', 
                      data=json.dumps({'name': 'Old Name', 'quantity': 5, 'price': 10.0}),
                      content_type='application/json')
        product_id = json.loads(res.get_data(as_text=True))['id']
        
        response = self.app.put(f'/products/{product_id}',
                                data=json.dumps({'name': 'New Name'}),
                                content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(json.loads(response.get_data(as_text=True))['name'], 'New Name')

    def test_delete_product(self):
        res = self.app.post('/products', 
                      data=json.dumps({'name': 'To Delete', 'quantity': 1, 'price': 1.0}),
                      content_type='application/json')
        product_id = json.loads(res.get_data(as_text=True))['id']
        
        response = self.app.delete(f'/products/{product_id}')
        self.assertEqual(response.status_code, 200)
        
        response = self.app.get(f'/products/{product_id}')
        self.assertEqual(response.status_code, 404)

if __name__ == '__main__':
    unittest.main()

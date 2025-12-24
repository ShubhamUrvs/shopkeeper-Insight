import http.server
import socketserver
import json
import os
from http import HTTPStatus

PORT = 8000
HOST = 'localhost'
FRONTEND_DIR = os.path.join(os.path.dirname(__file__), '..', 'frontend')
DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=FRONTEND_DIR, **kwargs)

    def do_GET(self):
        if self.path.startswith('/api'):
            self.handle_api_get()
        else:
            super().do_GET()

    def do_POST(self):
        if self.path.startswith('/api'):
            self.handle_api_post()
        else:
            self.send_error(HTTPStatus.NOT_FOUND, "Invalid endpoint")

    def do_PUT(self):
        if self.path.startswith('/api'):
            self.handle_api_put()
        else:
            self.send_error(HTTPStatus.NOT_FOUND, "Invalid endpoint")
            
    def do_DELETE(self):
        if self.path.startswith('/api'):
            self.handle_api_delete()
        else:
            self.send_error(HTTPStatus.NOT_FOUND, "Invalid endpoint")

    def handle_api_get(self):
        if self.path == '/api/products':
            try:
                with open(os.path.join(DATA_DIR, 'products.json'), 'r') as f:
                    products = json.load(f)
                self.send_response(HTTPStatus.OK)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps(products).encode())
            except FileNotFoundError:
                self.send_error(HTTPStatus.NOT_FOUND, "Products file not found")
        elif self.path == '/api/sales':
            try:
                with open(os.path.join(DATA_DIR, 'sales.json'), 'r') as f:
                    sales = json.load(f)
                self.send_response(HTTPStatus.OK)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps(sales).encode())
            except FileNotFoundError:
                self.send_error(HTTPStatus.NOT_FOUND, "Sales file not found")
        else:
            self.send_error(HTTPStatus.NOT_FOUND, "Invalid API endpoint")

    def handle_api_post(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        data = json.loads(post_data)

        if self.path == '/api/products':
            try:
                with open(os.path.join(DATA_DIR, 'products.json'), 'r+') as f:
                    products = json.load(f)
                    new_id = max([p['id'] for p in products]) + 1 if products else 1
                    data['id'] = new_id
                    products.append(data)
                    f.seek(0)
                    json.dump(products, f, indent=4)
                self.send_response(HTTPStatus.CREATED)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps(data).encode())
            except (FileNotFoundError, json.JSONDecodeError) as e:
                self.send_error(HTTPStatus.INTERNAL_SERVER_ERROR, f"Error processing products file: {e}")

        elif self.path == '/api/billing':
            try:
                with open(os.path.join(DATA_DIR, 'sales.json'), 'r+') as f_sales, \
                     open(os.path.join(DATA_DIR, 'products.json'), 'r+') as f_products:
                    sales = json.load(f_sales)
                    products = json.load(f_products)
                    
                    # Update product quantities
                    for item in data['items']:
                        for product in products:
                            if product['id'] == item['id']:
                                product['quantity'] -= item['quantity']
                                break
                    
                    f_products.seek(0)
                    f_products.truncate()
                    json.dump(products, f_products, indent=4)

                    # Add to sales
                    sales.append(data)
                    f_sales.seek(0)
                    f_sales.truncate()
                    json.dump(sales, f_sales, indent=4)

                self.send_response(HTTPStatus.CREATED)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({"message": "Billing successful"}).encode())
            except (FileNotFoundError, json.JSONDecodeError, KeyError) as e:
                self.send_error(HTTPStatus.INTERNAL_SERVER_ERROR, f"Error processing billing: {e}")

        else:
            self.send_error(HTTPStatus.NOT_FOUND, "Invalid API endpoint")
            
    def handle_api_put(self):
        content_length = int(self.headers['Content-Length'])
        put_data = self.rfile.read(content_length)
        data = json.loads(put_data)
        
        if self.path.startswith('/api/products/'):
            product_id = int(self.path.split('/')[-1])
            try:
                with open(os.path.join(DATA_DIR, 'products.json'), 'r+') as f:
                    products = json.load(f)
                    product_found = False
                    for i, product in enumerate(products):
                        if product['id'] == product_id:
                            products[i] = data
                            product_found = True
                            break
                    if not product_found:
                        self.send_error(HTTPStatus.NOT_FOUND, "Product not found")
                        return
                        
                    f.seek(0)
                    f.truncate()
                    json.dump(products, f, indent=4)
                    
                self.send_response(HTTPStatus.OK)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps(data).encode())
            except (FileNotFoundError, json.JSONDecodeError) as e:
                self.send_error(HTTPStatus.INTERNAL_SERVER_ERROR, f"Error processing products file: {e}")
        else:
            self.send_error(HTTPStatus.NOT_FOUND, "Invalid API endpoint")

    def handle_api_delete(self):
        if self.path.startswith('/api/products/'):
            product_id = int(self.path.split('/')[-1])
            try:
                with open(os.path.join(DATA_DIR, 'products.json'), 'r+') as f:
                    products = json.load(f)
                    original_len = len(products)
                    products = [p for p in products if p['id'] != product_id]
                    
                    if len(products) == original_len:
                        self.send_error(HTTPStatus.NOT_FOUND, "Product not found")
                        return
                        
                    f.seek(0)
                    f.truncate()
                    json.dump(products, f, indent=4)
                    
                self.send_response(HTTPStatus.NO_CONTENT)
                self.end_headers()
            except (FileNotFoundError, json.JSONDecodeError) as e:
                self.send_error(HTTPStatus.INTERNAL_SERVER_ERROR, f"Error processing products file: {e}")
        else:
            self.send_error(HTTPStatus.NOT_FOUND, "Invalid API endpoint")

with socketserver.TCPServer((HOST, PORT), Handler) as httpd:
    print(f"Serving at http://{HOST}:{PORT}")
    httpd.serve_forever()

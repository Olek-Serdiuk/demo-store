import time
import random
from locust import HttpUser, task, between
import base64
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

class DemoStoreUser(HttpUser):
    wait_time = between(2, 5)
    host = "https://shop.55991414.xyz"
    connection_timeout = 10.0
    network_timeout = 10.0
    
    def on_start(self):
        auth_string = base64.b64encode("demo-test:m2pLLIF77cZpPs".encode()).decode()
        self.auth_headers = {
            "Authorization": f"Basic {auth_string}"
        }
        # Disable SSL verification
        self.client.verify = False
    
    @task(3)
    def view_homepage(self):
        try:
            homepage_headers = self.auth_headers.copy()
            homepage_headers["Referer"] = f"{self.host}/"
            response = self.client.get("/frontend/index.html", headers=homepage_headers)
            if response.status_code != 200:
                print(f"Homepage failed with status {response.status_code}: {response.text}")
        except Exception as e:
            print(f"Homepage request failed with exception: {e}")
    
    @task(2)
    def view_product_detail(self):
        product_id = random.randint(1, 5)
        try:
            # Load the product HTML page
            product_headers = self.auth_headers.copy()
            product_headers["Referer"] = f"{self.host}/frontend/index.html"
            response = self.client.get(f"/frontend/product.html?id={product_id}", headers=product_headers)
            if response.status_code != 200:
                print(f"Product detail failed with status {response.status_code}: {response.text}")
                return
            
            # Simulate the JavaScript API calls that the product page makes
            self.simulate_product_api_calls(product_id)
            
        except Exception as e:
            print(f"Product detail request failed with exception: {e}")
    
    def simulate_product_api_calls(self, product_id):
        """Simulate all the API calls made by the product page JavaScript"""
        product_name = f"product_{product_id}"  # We'll use a generic name since we don't know the actual name
        
        # Create headers with referer from the product page
        api_headers = self.auth_headers.copy()
        api_headers["Referer"] = f"{self.host}/frontend/product.html?id={product_id}"
        
        # API calls made in parallel by the product page
        api_calls = [
            f"/api/products/{product_id}/full",
            f"/api/product-city?product_id={product_id}",
            f"/api/product-price?product_id={product_id}", 
            f"/api/product-category?product_id={product_id}",
            f"/api/product-stock?product_id={product_id}",
            f"/api/product-availability?product_id={product_id}",
            f"/api/product-review-count?product_name={product_name}",
            f"/api/product-average-rating?product_name={product_name}"
        ]
        
        for api_endpoint in api_calls:
            try:
                response = self.client.get(api_endpoint, headers=api_headers)
                if response.status_code != 200:
                    print(f"API call {api_endpoint} failed with status {response.status_code}")
            except Exception as e:
                print(f"API call {api_endpoint} failed with exception: {e}")
    
    @task(1)
    def load_products_api(self):
        """Test the products API endpoint called by the homepage"""
        try:
            api_headers = self.auth_headers.copy()
            api_headers["Referer"] = f"{self.host}/frontend/index.html"
            response = self.client.get("/api/products", headers=api_headers)
            if response.status_code != 200:
                print(f"Products API failed with status {response.status_code}: {response.text}")
        except Exception as e:
            print(f"Products API request failed with exception: {e}")




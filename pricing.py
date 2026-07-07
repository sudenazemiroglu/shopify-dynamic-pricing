import os
import requests
import json
import logging
from time import sleep

# Loglama ayarları
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Konfigürasyon (Gerçek projede Environment Variables kullanılır)
SHOPIFY_STORE_URL = os.getenv("SHOPIFY_STORE_URL", "senin-magazan.myshopify.com")
ACCESS_TOKEN = os.getenv("SHOPIFY_ACCESS_TOKEN", "shpat_xxxxxxxxxxxxxxxxxxxxx")
API_VERSION = "2024-01"

class ShopifyPricingOptimizer:
    def __init__(self, store_url, token, version):
        self.base_url = f"https://{store_url}/admin/api/{version}"
        self.headers = {
            "Content-Type": "application/json",
            "X-Shopify-Access-Token": token
        }

    def get_product_inventory(self, product_id):
        """Ürün varyant detaylarını ve stok seviyelerini çeker."""
        url = f"{self.base_url}/products/{product_id}.json"
        try:
            response = requests.get(url, headers=self.headers)
            if response.status_code == 200:
                return response.json().get('product', {})
            logging.error(f"Ürün çekilemedi {product_id}: {response.text}")
        except Exception as e:
            logging.error(f"Shopify bağlantı hatası: {str(e)}")
        return None

    def update_variant_price(self, variant_id, new_price):
        """Shopify Admin API üzerinden spesifik bir varyantın fiyatını günceller."""
        url = f"{self.base_url}/variants/{variant_id}.json"
        payload = {
            "variant": {
                "id": variant_id,
                "price": f"{new_price:.2f}"
            }
        }
        try:
            response = requests.put(url, headers=self.headers, json=payload)
            if response.status_code == 200:
                logging.info(f"Başarılı! Varyant {variant_id} fiyatı güncellendi: {new_price} TL")
                return True
            logging.error(f"Fiyat güncelleme hatası {variant_id}: {response.text}")
        except Exception as e:
            logging.error(f"Güncelleme sırasında istisna: {str(e)}")
        return False

    def calculate_dynamic_price(self, base_price, current_inventory, competitor_price):
        """
        Algoritmik Fiyatlandırma Mantığı:
        Yüksek Stok -> Stoğu eritmek için fiyatı biraz düşür.
        Düşük Stok + Yüksek Talep -> Kâr marjını maksimize etmek için fiyatı artır.
        """
        optimized_price = base_price
        
        # Stok eritme kuralları
        if current_inventory > 100:
            optimized_price *= 0.90  # %10 indirim
        elif current_inventory < 10:
            optimized_price *= 1.15  # Azlıktan dolayı %15 zam
            
        # Rakip analizi
        if competitor_price < optimized_price * 0.95:
            # Rakiple eşleş ama taban fiyatın %15'inden aşağı inme
            optimized_price = max(competitor_price, base_price * 0.85)
            
        return round(optimized_price, 2)

if __name__ == "__main__":
    optimizer = ShopifyPricingOptimizer(SHOPIFY_STORE_URL, ACCESS_TOKEN, API_VERSION)
    
    # Test verileri
    mock_variant_id = 1111111111
    base_retail_price = 299.99
    current_stock = 5
    market_competitor_price = 310.00
    
    logging.info("Dinamik Fiyatlandırma Döngüsü Başlıyor...")
    
    new_target_price = optimizer.calculate_dynamic_price(base_retail_price, current_stock, market_competitor_price)
    logging.info(f"Hesaplanan Hedef Fiyat: {new_target_price} TL (Taban: {base_retail_price}, Stok: {current_stock})")
    
    optimizer.update_variant_price(mock_variant_id, new_target_price)
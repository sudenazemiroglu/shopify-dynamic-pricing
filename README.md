# Shopify AI Dynamic Pricing Optimizer 🚀

Bu proje, Shopify mağazalarındaki ürün fiyatlarını stok durumuna ve rakip fiyatlarına göre otomatik olarak optimize eden algoritmik bir Python scriptidir. 

## 📌 Çözdüğü Sorun
E-ticaret satıcıları binlerce ürünün fiyatını manuel güncelleyemez. Bu script, Shopify Admin API'sini kullanarak:
- Stok fazlası olan ürünlerde otomatik indirim uygular (Stok eritme).
- Stoğu azalan ürünlerde fiyatı artırarak kâr marjını maksimize eder.
- Rakip fiyatlarının altına inmeden akıllı taban fiyat koruması sağlar.

## 🛠 Kullanılan Teknolojiler
- **Dil:** Python
- **API:** Shopify Admin API (REST)
- **Kütüphaneler:** `requests`, `json`, `logging`

## ⚙️ Kurulum
1. Repoyu klonlayın.
2. `requirements.txt` üzerinden bağımlılıkları yükleyin.
3. `.env` dosyanızı oluşturup `SHOPIFY_STORE_URL` ve `SHOPIFY_ACCESS_TOKEN` bilgilerinizi girin.
4. `python pricing.py` komutuyla döngüyü başlatın.
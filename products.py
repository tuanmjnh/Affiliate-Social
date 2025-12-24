import requests
from datetime import datetime
# ===================== HÀM API SẢN PHẨM ===================== #


def fetch_products(page_size=5):
    url = "https://cungnhaulamgiau.vn/api/proxy/bff/variations/search"
    payload = {
        "is_flash_sale": "T",
        "page_num": 1,
        "page_size": page_size,
        "sort_by_string": "TD"
    }
    headers = {"Content-Type": "application/json"}
    try:
        res = requests.post(url, json=payload, headers=headers, timeout=10)
        res.raise_for_status()
        data = res.json()
        items = data.get("items") or data.get("data", {}).get("items", [])
        return items
    except Exception as e:
        print("❌ Lỗi API:", e)
        return []


# ===================== HÀM FORMAT NỘI DUNG ===================== #
def format_products_message(products):
    lines = [f"🔥 FLASH SALE MỚI NHẤT ({datetime.now().strftime('%d/%m %H:%M')}) 🔥\n"]
    for p in products:
        name = p.get("product_name", "")
        price = p.get("salePrice") or p.get("price_public", 0)
        pid = p.get("product_id")
        ptype = (p.get("product_type") or "").lower()
        link = f"https://cungnhaulamgiau.vn/_{ptype}{pid}"
        lines.append(f"• {name}\n💰 {price:,}đ\n🔗 {link}\n")
    return "\n".join(lines)[:9500]

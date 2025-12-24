import time
from profile_manager import create_chrome_driver
from zalo_sender import is_logged_in, send_message_to_group
from products import fetch_products, format_products_message

# Danh sách nhóm cần gửi
GROUPS = ["Flash Sale", "Khuyến mãi Hot", "Group Test"]
DELAY_BETWEEN_GROUPS = 5  # Giây


def main():
    driver = create_chrome_driver(profile_name='zalo', headless=False, timeout_load=20)
    driver.get("https://chat.zalo.me")

    # Chờ đăng nhập
    print("⏳ Kiểm tra đăng nhập Zalo...")
    while not is_logged_in(driver):
        print("⚠ Vui lòng đăng nhập Zalo Web...")
        time.sleep(5)
    print("✅ Đã đăng nhập thành công!")

    # Lấy dữ liệu sản phẩm
    try:
        products = fetch_products()
        message = format_products_message(products)
    except Exception as e:
        print(f"❌ Lỗi lấy sản phẩm: {e}")
        message = "🔥 Flash Sale hôm nay đang cập nhật!"

    # Gửi tin nhắn
    for group in GROUPS:
        send_message_to_group(driver, group, message)
        time.sleep(DELAY_BETWEEN_GROUPS)

    print("🎉 Hoàn tất gửi tin nhắn cho tất cả nhóm!")
    input("Nhấn Enter để đóng trình duyệt...")
    driver.quit()


if __name__ == "__main__":
    main()

import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

ZALO_URL = "https://chat.zalo.me"


def get_profile_path(profile_name: str = "zalo") -> str:
    """Trả về đường dẫn thư mục lưu profile Chrome"""
    base_dir = os.path.join(os.getcwd(), "profiles")
    os.makedirs(base_dir, exist_ok=True)
    return os.path.join(base_dir, profile_name)


def create_chrome_driver(profile_name: str = "zalo", headless: bool = False, timeout_load: int = 20):
    """Khởi tạo driver Chrome kèm profile (để lưu đăng nhập Zalo)"""
    profile_path = get_profile_path(profile_name)
    options = Options()

    if headless:
        options.add_argument("--headless=new")

    options.add_argument(f"--user-data-dir={profile_path}")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1366,768")
    options.add_argument("--log-level=3")
    options.add_experimental_option("detach", True)  # Không tự đóng trình duyệt

    driver = webdriver.Chrome(options=options)
    driver.set_page_load_timeout(timeout_load)
    driver.set_script_timeout(timeout_load)
    return driver


def open_profile(profile_name: str = "zalo"):
    """Mở trình duyệt với profile đã lưu"""
    print(f"🔓 Đang mở profile: {profile_name}")
    driver = create_chrome_driver(profile_name=profile_name, headless=False)
    driver.get(ZALO_URL)
    print("✅ Trình duyệt đã mở, hãy kiểm tra đăng nhập.")
    return driver


def main():
    driver = create_chrome_driver(profile_name="zalo", headless=False)
    if not driver:
        return

    driver.get(ZALO_URL)
    print("🚀 Mở Zalo bằng profile sẵn có (không tự tắt).")

    # Tạm dừng chương trình để không đóng trình duyệt
    input("✅ Nhấn Enter để thoát và đóng Chrome...")

    # Khi bạn nhấn Enter thì mới đóng
    driver.quit()


if __name__ == "__main__":
    main()
# python - c "from profile_manager import open_profile_with_driver; open_profile_with_driver('zalo')"

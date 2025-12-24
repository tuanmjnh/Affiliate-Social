import time
import pyperclip
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, ElementNotInteractableException

INPUT_SEARCH = 'input[id="contact-search-input"]'
RICH_INPUT = '#chatInput #richInput'  # chính xác hơn so với DOM bạn gửi


def is_logged_in(driver):
    """Kiểm tra đã đăng nhập Zalo chưa"""
    try:
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, INPUT_SEARCH))
        )
        return True
    except:
        return False


def is_chat_box_visible(driver, timeout=10):
    """Kiểm tra khung chat đã sẵn sàng để nhập tin"""
    for i in range(5):
        try:
            element = WebDriverWait(driver, timeout).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, RICH_INPUT))
            )
            if element.is_displayed():
                return True
        except:
            time.sleep(1)
    return False


def send_message_to_group(driver, group_name, message):
    try:
        print(f"Đang gửi tin cho nhóm '{group_name}'...")

        # Tìm ô input
        search_box = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "input#contact-search-input"))
        )
        search_box.clear()
        search_box.send_keys(group_name)
        time.sleep(2)

        # 2. Chọn nhóm trong kết quả tìm kiếm
        # group_element = WebDriverWait(driver, 10).until(
        #     EC.element_to_be_clickable((By.XPATH, f"//span[contains(text(), '{group_name}')]"))
        # )
        # group_element.click()
        # time.sleep(2)
        first_group = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "div.conv-item"))
        )
        first_group.click()
        time.sleep(2)

        # 3. Lấy ô chat
        chat_box = driver.find_element(By.ID, "richInput")
        if not chat_box:
            raise Exception("Không tìm thấy ô nhập chat.")

        # 4. Dán nội dung từ clipboard
        pyperclip.copy(message)
        chat_box.click()
        ActionChains(driver).key_down(Keys.CONTROL).send_keys('v').key_up(Keys.CONTROL).perform()
        time.sleep(0.5)

        # 5. Thử gửi bằng Enter
        try:
            chat_box.send_keys(Keys.ENTER)
        except Exception:
            print("⚠ Không gửi được bằng ENTER — chuyển sang click nút Gửi.")

            try:
                send_button = driver.find_element(By.CSS_SELECTOR, "div.send-msg-btn")
                send_button.click()
            except NoSuchElementException:
                print("❌ Không tìm thấy nút gửi tin nhắn.")
                return False

        print(f"✅ Đã gửi tin thành công cho nhóm '{group_name}'.")
        return True

    except NoSuchElementException:
        print(f"❌ Không tìm thấy nhóm '{group_name}'.")
    except ElementNotInteractableException:
        print(f"⚠ Không thể tương tác với nhóm '{group_name}'. Có thể chưa load xong.")
    except Exception as e:
        print(f"❌ Lỗi gửi tin cho nhóm '{group_name}': {e}")
    return False

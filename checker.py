import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
import time

def spot_spider(first_formula: str, second_formula: str) -> bool:
    """
    使用 Selenium 爬取 Spot LTL 比较结果
    :param first_formula: 第一个 LTL 公式
    :param second_formula: 第二个 LTL 公式
    :return: 是否包含 equivalent 字样
    """
    options = Options()
    options.add_argument('--headless')
    options.add_argument('--disable-gpu')
    options.add_argument('--no-sandbox')

    driver = webdriver.Chrome(options=options)
    driver.get("https://spot.lre.epita.fr/app/")

    try:
        # 点击 Compare 标签
        compare_tab = WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, "//button[.//span[text()='Compare']]"))
        )
        compare_tab.click()
    except Exception as e:
        print("未找到 Compare 标签页:", e)
        driver.quit()
        return False

    try:
        inputs = WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, "input[type='text']"))
        )
        inputs[0].clear()
        inputs[0].send_keys(first_formula)
        inputs[1].clear()
        inputs[1].send_keys(second_formula + Keys.RETURN)  # 使用 Keys.RETURN 提交
    except Exception as e:
        print("无法填写公式:", e)
        driver.quit()
        return False

    try:
        # 等待结果段落（如：The formulas are equivalent.）
        result_element = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "/html/body/div/div/div/div[4]/p"))
        )
        result_text = result_element.text.strip()
        print(f"比较结果：{result_text}")
        driver.quit()
        return True if "equivalent" in result_text else False
    except Exception as e:
        print("结果提取失败：", e)
        driver.quit()
        return False
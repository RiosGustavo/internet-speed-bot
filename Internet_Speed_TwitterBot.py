from selenium import webdriver
from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import WebDriverWait

from selenium.webdriver.support import expected_conditions as EC
import os
from dotenv import load_dotenv
from selenium.common.exceptions import  TimeoutException
import time
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

PROMETIDO_ABAJO = 327.71
PROMETIDO_ARRIBA = 298.


EMAIL =  os.getenv("EMAIL")
PASSWORD = os.getenv("PASSWORD")


class InternetSpeedTwitterBot:
    def __init__(self):
        self.driver = webdriver.Chrome(options=chrome_options)
        self.down = 0
        self.up = 0

    def get_internet_speed(self):
        self.driver.get("https://www.speedtest.net/es")
        time.sleep(2)

        inicio_button = self.driver.find_element(By.XPATH,
                                            '//button[.//*[normalize-space(text())="INICIO"]]')
        inicio_button.click()
        WebDriverWait(self.driver, 90).until(EC.url_contains("/result/"))
        wait = WebDriverWait(self.driver, 5)
        try:
            desestimar_buton = wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[title="Desestimar"]'))
            )
            desestimar_buton.click()
        except TimeoutException:
            pass

        abajo_text = self.driver.find_element(
            By.XPATH, '//p[contains(normalize-space(.), "Descarga")]/following-sibling::h3'
        ).text.strip()
        self.down = float(abajo_text)
        print(self.down)

        arriba_text = self.driver.find_element(
            By.XPATH, '//p[contains(normalize-space(.), "Subida")]/following-sibling::h3'
        ).text.strip()
        self.up = float(arriba_text)
        print(self.up)





    def tweet_at_provider(self):
        self.driver.switch_to.new_window("tab")
        self.driver.get("https://app.100daysofpython.dev/services/y")
        time.sleep(2)

        cookies_button = self.driver.find_element(By.CLASS_NAME, "y-btn-primary")
        cookies_button.click()
        google_button = self.driver.find_element(By.XPATH,
                                            '//a[normalize-space(text())="Log in"]')
        google_button.click()

        email = self.driver.find_element(By.ID, "email")
        email.send_keys(EMAIL)

        password = self.driver.find_element(By.ID, "password")
        password.send_keys(PASSWORD)

        log_in = self.driver.find_element(By.TAG_NAME, "button")
        log_in.click()
        time.sleep(2)
        texto_twiter = self.driver.find_element(By.ID, "tweet-compose")
        texto_twiter.send_keys(f"Estos son los valores prometidos por la compañia Tigo:\n DESCARGA: {PROMETIDO_ABAJO} SUBIDA: {PROMETIDO_ARRIBA}\n"
                               f"y esto son los valores reales de\n"
                               f"DESCARGA: {self.down} y SUBIDA: {self.up} ")
        post_button = self.driver.find_element(By.ID, "post-btn")
        post_button.click()
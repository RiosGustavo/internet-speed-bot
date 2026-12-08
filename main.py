import os
from dotenv import load_dotenv
from selenium import webdriver

# Cargar variables de entorno antes de importar el bot
load_dotenv()

from Internet_Speed_TwitterBot import InternetSpeedTwitterBot

PROMETIDO_ABAJO = 327.71
PROMETIDO_ARRIBA = 298.27

user_data_dir = os.path.join(os.getcwd(), "chrome_profile")

# Configurar Chrome antes de crear el bot si quieres reutilizar el perfil
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
chrome_options.add_argument(f"--user-data-dir={user_data_dir}")

internet_speed = InternetSpeedTwitterBot()
internet_speed.get_internet_speed()
internet_speed.tweet_at_provider()
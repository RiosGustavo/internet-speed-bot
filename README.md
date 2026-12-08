# 🚀 Internet Speed Bot (`internet-speed-bot`)

Bot automatizado en **Python** y **Selenium** que mide la velocidad real de descarga y subida en **Speedtest.net**, la contrasta frente a los valores prometidos en el plan contratado y publica el reporte en la plataforma de práctica **Y**.

---

## ✨ Características

- **Medición automatizada en Speedtest:** inicia la prueba, espera hasta que la URL avance a `/result/`, cierra el modal de *"Desestimar"* si aparece y extrae descarga (`self.down`) y subida (`self.up`) en `float` mediante selectores `XPath` y `CSS_SELECTOR`.
- **Flujo organizado en clase (`InternetSpeedTwitterBot`):** separa la inicialización del navegador, la obtención de métricas y la publicación en métodos claros.
- **Publicación en Y:** abre una nueva pestaña en el mismo navegador, gestiona cookies e inicio de sesión y publica el reporte con las velocidades reales vs. prometidas.
- **Seguridad con `.env` y `.gitignore`:** las credenciales (`EMAIL` y `PASSWORD`) se cargan con `python-dotenv` y quedan excluidas del control de versiones junto con `.venv/`, `chrome_profile/` y `__pycache__/`.

---

## 🛠️ Tecnologías utilizadas

- **Python 3**
- **Selenium WebDriver** (`webdriver.Chrome`, `WebDriverWait`, `expected_conditions`)
- **python-dotenv** (`load_dotenv`, `os.getenv`)

---

## 📁 Estructura del proyecto

```text
internet-speed-bot/
├── .env
├── .gitignore
├── Internet_Speed_TwitterBot.py
├── main.py
└── README.md

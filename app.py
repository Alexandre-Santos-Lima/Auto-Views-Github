from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import WebDriverException
from webdriver_manager.chrome import ChromeDriverManager
import time

URL = "https://github.com/Alexandre-Santos-Lima"
TEMPO_FECHADO = 1  # pausa mínima entre abrir e fechar abas

# Configurações do Chrome
chrome_options = Options()
chrome_options.add_argument("--disable-notifications")
chrome_options.add_argument("--start-maximized")
chrome_options.add_argument("--disable-infobars")
chrome_options.add_argument("--disable-extensions")

# Inicia o navegador uma única vez
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)

contador = 0

try:
    while True:
        contador += 1
        print(f"Abrindo aba {contador}...")

        try:
            # Abre nova aba e vai para a URL
            driver.execute_script(f"window.open('{URL}', '_blank');")
            driver.switch_to.window(driver.window_handles[-1])

            # Aguarda bem pouco tempo, não travando se a página demorar
            time.sleep(1)

        except WebDriverException as e:
            print(f"Erro ao abrir aba {contador}: {e}")

        # Fecha a aba atual
        try:
            driver.close()
        except WebDriverException:
            pass  # ignora caso já tenha sido fechada

        # Retorna para a aba inicial
        driver.switch_to.window(driver.window_handles[0])

        print(f"Aba {contador} fechada.")
        time.sleep(TEMPO_FECHADO)

except KeyboardInterrupt:
    print(f"\nExecução interrompida. Total de abas abertas e fechadas: {contador}")
    driver.quit()

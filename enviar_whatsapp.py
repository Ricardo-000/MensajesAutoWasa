from selenium import webdriver
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

options = Options()
options.add_argument(r"C:\Users\richa\AppData\Local\Microsoft\Edge\User Data\Default")  # perfil donde ya tienes sesión
options.add_argument("--disable-extensions")
options.add_argument("--disable-gpu")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--no-sandbox")
options.add_argument("--disable-infobars")
options.add_argument("--start-maximized")

service = EdgeService(executable_path="msedgedriver.exe")
driver = webdriver.Edge(service=service, options=options)

driver.get("https://web.whatsapp.com")
print("✅ WhatsApp Web cargado, esperando sesión...")

# Espera a que cargue y se inicie sesión si no está ya
time.sleep(35)

# Busca la caja de búsqueda de contactos/grupos
search_box = driver.find_element(By.XPATH, '//div[@contenteditable="true"][@data-tab="3"]')
search_box.click()
time.sleep(1)

# Escribe el nombre del contacto o grupo
contact_name = "Jeringas"
search_box.send_keys(contact_name)
time.sleep(2)  # espera resultados

# Presiona ENTER para abrir chat
search_box.send_keys(Keys.ENTER)
time.sleep(2)

# Selecciona la caja para escribir mensaje
message_box = driver.find_element(By.XPATH, '//div[@contenteditable="true"][@data-tab="10"]')
message_box.click()
time.sleep(1)

# Escribe y envía el mensaje
message = "Y que vas a cenar pa"
message_box.send_keys(message)
message_box.send_keys(Keys.ENTER)
time.sleep(5)

print("✅ Mensaje enviado!")

# Opcional: cerrar navegador
# driver.quit()

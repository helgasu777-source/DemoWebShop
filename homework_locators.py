# pip install selenium - установка селениум в терминале
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window() # развернуть окно браузера
driver.implicitly_wait(10) # ждать 10 сек до появления элемента
driver.get("https://tricentis.com")

# ==========================================
# п.1: 10 по TAG_NAME и 10 по CSS_SELECTOR
# ==========================================

# --- 10 локаторов по TAG_NAME ---
# ---шапка и низ сделаны через тег <div> с классами, а не через HTML5-теги <header> и <footer>
tag_1 = driver.find_element(By.TAG_NAME, "header")
tag_2 = driver.find_element(By.TAG_NAME, "nav")
tag_3 = driver.find_element(By.TAG_NAME, "button")
tag_4 = driver.find_element(By.TAG_NAME, "footer")
tag_5 = driver.find_element(By.TAG_NAME, "section")
tag_6 = driver.find_element(By.TAG_NAME, "div")
tag_7 = driver.find_element(By.TAG_NAME, "a")
tag_8 = driver.find_element(By.TAG_NAME, "img")
tag_9 = driver.find_element(By.TAG_NAME, "h1")
tag_10 = driver.find_element(By.TAG_NAME, "p") #замена на p

# --- 10 локаторов по CSS_SELECTOR ---
css_1 = driver.find_element(By.CSS_SELECTOR, "a[href='/one']")                        # Кнопка Learn more (Tricentis One)
css_2 = driver.find_element(By.CSS_SELECTOR, "a[href='#masthead-action']")           # Ссылка Skip to content
css_3 = driver.find_element(By.CSS_SELECTOR, "img[alt='logo']")                      # Логотип Tricentis в шапке
css_4 = driver.find_element(By.CSS_SELECTOR, "a[href='/solutions/ai-powered-solutions']") # Ссылка AI-powered quality
css_5 = driver.find_element(By.CSS_SELECTOR, "a[href='/sap']")                       # Ссылка SAP
css_6 = driver.find_element(By.CSS_SELECTOR, "a[href='/salesforce']")                # Ссылка Salesforce
css_7 = driver.find_element(By.CSS_SELECTOR, "a[href='/company/careers']")           # Ссылка Careers в подвале
css_8 = driver.find_element(By.CSS_SELECTOR, "a[href='/solutions/cloud-migration']")            # Ссылка Privacy Policy
css_9 = driver.find_element(By.CSS_SELECTOR, "a[href='/sitemap']")                   # Ссылка Sitemap
css_10 = driver.find_element(By.CSS_SELECTOR, "img[alt='Tricentis Logo']")           # Логотип в подвале

# ==========================================
# п. 2: By.CLASS_NAME, By.ID, By.NAME, By.XPATH
# ==========================================

# --- По ID (By.ID) ---
el_id_1 = driver.find_element(By.ID, "masthead-action")
el_id_2 = driver.find_element(By.ID, "__next")

# --- По классу (By.CLASS_NAME) ---
el_class_1 = driver.find_element(By.CLASS_NAME, "SkipToContent_skip-content__SrdWb")
el_class_2 = driver.find_element(By.CLASS_NAME, "Button_button-underline__8TyaS")
el_class_3 = driver.find_element(By.CLASS_NAME, "TextLink_text-link__0yJX0")

# --- По имени / атрибуту (By.NAME / By.XPATH) ---
el_attr_1 = driver.find_element(By.XPATH, "//*[@alt='logo']")
el_attr_2 = driver.find_element(By.XPATH, "//*[@href='/one']")
el_attr_3 = driver.find_element(By.XPATH, "//*[@alt='Tricentis Logo']")

# --- 10 локаторов по XPATH ---
xpath_1 = driver.find_element(By.XPATH, "//a[@href='/one']")
xpath_2 = driver.find_element(By.XPATH, "//img[@alt='logo']")
xpath_3 = driver.find_element(By.XPATH, "//a[@href='/solutions/ai-powered-solutions']")
xpath_4 = driver.find_element(By.XPATH, "//a[@href='/sap']")
xpath_5 = driver.find_element(By.XPATH, "//a[@href='/salesforce']")
xpath_6 = driver.find_element(By.XPATH, "//a[@href='/company/careers']")
xpath_7 = driver.find_element(By.XPATH, "//a[@href='/solutions/cloud-migration']")
xpath_8 = driver.find_element(By.XPATH, "//a[@href='/sitemap']")
xpath_9 = driver.find_element(By.XPATH, "//img[@alt='Tricentis Logo']")
xpath_10 = driver.find_element(By.XPATH, "//footer//a[contains(text(),'Sitemap')]")

print("Все локаторы успешно найдены!") # при успешном выполнении вывести в консоль
driver.quit() #  чтобы браузер закрывался после проверки всех локаторов.
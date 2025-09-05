# from appium import webdriver
# from appium.options.ios import XCUITestOptions
# import time
#
# # создаём объект опций
# options = XCUITestOptions()
# options.platformName = "iOS"
# options.platformVersion = "17.0"
# options.deviceName = "iPhone 15 Pro"
# options.bundleId = "com.apple.Preferences"  # встроенное приложение Settings
#
# # подключаемся к Appium серверу
# driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
#
# print("✅ Симулятор запущен и Appium подключился!")
#
# time.sleep(5)  # держим сессию 5 секунд
# #
# # driver.quit()
# from appium import webdriver
# from appium.options.ios import XCUITestOptions
# import time
#
# print("🚀 Настраиваем опции для симулятора")
# options = XCUITestOptions()
# options.platformName = "iOS"
# options.platformVersion = "17.0"
# options.deviceName = "iPhone SE"
# options.bundleId = "com.apple.Preferences"  # встроенное приложение Settings
#
# print("🚀 Подключаемся к Appium серверу")
# driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
# print("✅ Подключение прошло")
#
# time.sleep(5)  # держим сессию 5 секунд
#
# print("🛑 Закрываем сессию")
# driver.quit()
# print("✅ Сессия закрыта")




from appium import webdriver
from appium.options.ios import XCUITestOptions
import time

options = XCUITestOptions()
options.platformName = "iOS"
options.platformVersion = "17.0"
options.deviceName = "iPhone 15 Pro"
options.bundleId = "com.apple.Preferences"
print("✅ первый якорь")
driver = webdriver.Remote("http://127.0.0.1:4723", options=options)

print("✅ Сессия запущена")
time.sleep(5)
driver.quit()


# from appium import webdriver
# from appium.options.ios import XCUITestOptions
# import time
#
# # ===============================
# # Настройка опций для симулятора
# # ===============================
# options = XCUITestOptions()
# options.platformName = "iOS"
# options.platformVersion = "17.0"  # версия iOS симулятора
# options.deviceName = "iPhone 15 Pro"  # не обязательно, можно оставить только UDID
# options.udid = "8E06CA7E-BB50-44A0-A211-3D46CAD4ECCE"  # точный UDID симулятора
# options.bundleId = "com.apple.Preferences"  # любое приложение, например Настройки
# options.wdaStartupRetryInterval = 10000  # увеличивает таймаут запуска WDA
# options.wdaStartupRetryAttempts = 5     # сколько раз пытаться стартовать WDA
#
# # ===============================
# # Подключение к Appium серверу
# # ===============================
# driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
#
# print("🚀 Подключение к симулятору успешно!")
#
# # ===============================
# # Пример действий: открываем Настройки
# # ===============================
# time.sleep(5)  # даем симулятору прогрузиться
# print(driver.page_source[:500])  # выводим первые 500 символов xml структуры UI
#
# # ===============================
# # Закрываем сессию
# # ===============================
# driver.quit()
# print("✅ Сессия завершена")

#
# from appium import webdriver
# from appium.options.ios import XCUITestOptions
# import time
#
# # Настройка опций для iOS симулятора
# options = XCUITestOptions()
# options.platformName = "iOS"
# options.platformVersion = "17.0"  # версия симулятора
# options.deviceName = "iPhone 15 Pro"  # название симулятора
# options.udid = "8E06CA7E-BB50-44A0-A211-3D46CAD4ECCE"  # UDID симулятора
# options.app = "com.apple.Preferences"  # путь к .app (например, билд из Xcode)
#
# print("🚀 Подключаемся к Appium серверу...")
# driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
#
# print("✅ Приложение запущено на симуляторе!")
#
# # Ждем 5 секунд для проверки
# time.sleep(5)
#
# # Пример действия: вывести имя активного элемента (если есть)
# try:
#     print("Active element:", driver.switch_to.active_element)
# except Exception as e:
#     print("⚠️ Не удалось получить active element:", e)
#
# driver.quit()
# print("🛑 Тест завершен")

#
# from appium import webdriver
# from appium.options.ios import XCUITestOptions
#
# options = XCUITestOptions()
# options.platform_name = "iOS"
# options.device_name = "iPhone 15 Pro"   # симулятор, который booted
# options.app = "/path/to/your/app.app"   # путь к тестируемому приложению
#
# driver = webdriver.Remote("http://127.0.0.1:4723", options=options)


# from appium import webdriver
# from appium.options.ios import XCUITestOptions
#
# options = XCUITestOptions()
# options.platformName = "iOS"
# options.deviceName = "iPhone 15 Pro"
# options.platformVersion = "17.0"
# options.wdaLocalPort = 8100  # порт, на котором WDA слушает
# options.bundleId = "com.apple.calculator"  # Откроет Настройки
# # options.app = "/path/to/your/app.app"  # если есть тестируемое приложение
#
# driver = webdriver.Remote("http://127.0.0.1:4723", options=options)

#
# from appium import webdriver
# from appium.options.ios import XCUITestOptions
# import time
#
# print("🚀 Настраиваем опции для симулятора...")
#
# options = XCUITestOptions()
# options.platform_name = "iOS"
# options.device_name = "iPhone 15 Pro"      # название симулятора
# options.platform_version = "17.0"          # версия iOS симулятора
# options.app = "com.apple.Preferences"      # системное приложение "Настройки"
# # options.wda_local_port = 8100              # порт, на котором слушает WDA
#
# # Включаем автоматический запуск симулятора
# options.auto_launch = True
#
# print("🚀 Подключаемся к Appium серверу...")
#
# driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
#
# print("✅ Симулятор подключен. Работаем с приложением...")
#
# time.sleep(5)  # ждём пока приложение запустится
#
# # Например, найдём элемент по accessibility id
# try:
#     general = driver.find_element("accessibility id", "General")
#     print("Найден элемент General!")
# except Exception as e:
#     print("Ошибка поиска элемента:", e)
#
# # Завершаем сессию
# driver.quit()
# print("🚀 Тест завершён")
#
# from appium import webdriver
# from appium.options.ios import XCUITestOptions
#
# # Настраиваем опции
# options = XCUITestOptions()
# options.platform_name = "iOS"
# options.device_name = "iPhone 15 Pro"
# options.platform_version = "17.0.1"
# options.bundle_id = "com.apple.calculator"  # любое системное приложение
# options.wda_local_port = 8100
# options.auto_launch = False  # так как WDA уже запущен
#
# # Подключаемся к Appium серверу
# driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
#
# # Пример: открываем приложение и делаем что-то
# print(driver.page_source)
#
# # Завершение сессии
# driver.quit()
#
# from appium import webdriver
# import time
#
# caps = {
#     "platformName": "iOS",
#     "platformVersion": "17.0.1",
#     "deviceName": "iPhone 15",
#     "automationName": "XCUITest",
#     "bundleId": "com.apple.Preferences"
# }
#
# driver = webdriver.Remote("http://127.0.0.1:4723/wd/hub", caps)
#
# time.sleep(5)
# print(driver.page_source)   # вывести дерево элементов
#
# driver.quit()
# from appium import webdriver
# from appium.options.ios import XCUITestOptions
# import time
#
# # создаём объект опций
# options = XCUITestOptions()
# options.platform_name = "iOS"
# options.device_name = "iPhone 15 Pro"
# options.platform_version = "17.0"
# options.automation_name = "XCUITest"
# options.wda_local_port = 8100    # 👈 указываем WDA порт
# options.bundle_id = "com.apple.Preferences"  # системное приложение
#
# print("🚀 Подключаемся к Appium серверу...")
#
# # создаём драйвер
# driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
#
# print("✅ Симулятор подключен. Работаем с приложением...")
#
# time.sleep(5)
#
# try:
#     general = driver.find_element("accessibility id", "General")
#     print("Найден элемент General!")
# except Exception as e:
#     print("Ошибка поиска элемента:", e)
#
# driver.quit()
# print("🚀 Тест завершён")
#
# from appium import webdriver
# from appium.options.ios import XCUITestOptions
# import time
#
# # твой JSON caps
# caps = {
#     "platformName": "iOS",
#     "deviceName": "iPhone 15 Pro",
#     "platformVersion": "17.0",
#     "automationName": "XCUITest",
#     "wdaLocalPort": 8100,
#     "bundleId": "com.apple.Preferences"   # системное приложение "Настройки"
# }
#
# # преобразуем словарь в Options
# options = XCUITestOptions().load_capabilities(caps)
#
# print("🚀 Подключаемся к Appium серверу...")
# #
# driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
# #
# print("✅ Симулятор подключен. Работаем с приложением...")
# #
# time.sleep(5)
#
# try:
#     general = driver.find_element("accessibility id", "General")
#     print("Найден элемент General!")
# except Exception as e:
#     print("Ошибка поиска элемента:", e)
#
# driver.quit()
# print("🚀 Тест завершён")

# import requests
#
# resp = requests.get("http://127.0.0.1:8100/status")
# print(resp.json())
# import re
# from playwright.sync_api import Page, expect
#
#
# def test_has_title(page: Page):
#     page.goto("https://playwright.dev/")
#     expect(page).to_have_title(re.compile("Playwright"))
#
#
# def test_get_started_link(page: Page):
#     page.goto("https://playwright.dev/")
#
#     page.get_by_role("link", name="Get started").click()
#
#     heading = page.get_by_role("heading", name="Installation")
#     expect(heading).to_be_visible()
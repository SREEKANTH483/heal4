```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import unittest

class InvalidLoginTest(unittest.TestCase):
    def setUp(self):
        # Setup ChromeDriver
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)  # Implicit wait for 10 seconds

    def test_invalid_login(self):
        driver = self.driver
        driver.get("http://example.com/login")  # Replace with the actual login URL

        # Enter invalid username
        username_field = driver.find_element(By.ID, "username")  # Replace with actual username field ID
        username_field.clear()
        username_field.send_keys("invalidUser")

        # Enter invalid password
        password_field = driver.find_element(By.ID, "password")  # Replace with actual password field ID
        password_field.clear()
        password_field.send_keys("invalidPass")

        # Click Login button
        login_button = driver.find_element(By.ID, "loginButton")  # Replace with actual login button ID
        login_button.click()

        # Verify error message is displayed
        try:
            error_message = WebDriverWait(driver, 10).until(
                EC.visibility_of_element_located((By.ID, "errorMessage"))  # Replace with actual error message element ID
            )
            self.assertTrue(error_message.is_displayed(), "Error message is not displayed")
        except TimeoutException:
            self.fail("Error message was not displayed within the timeout period")

    def tearDown(self):
        # Teardown ChromeDriver
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()
```
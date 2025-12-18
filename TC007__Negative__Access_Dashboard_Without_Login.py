```python
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from webdriver_manager.chrome import ChromeDriverManager
import unittest

class TestAccessDashboardWithoutLogin(unittest.TestCase):

    def setUp(self):
        # Setup ChromeDriver
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)  # Implicit wait for 10 seconds

    def test_access_dashboard_without_login(self):
        driver = self.driver
        # Step 1: Open application
        driver.get("http://example.com")  # Replace with the actual application URL

        # Step 2: Attempt to navigate to Dashboard without login
        driver.get("http://example.com/dashboard")  # Replace with the actual dashboard URL

        # Step 3: Verify redirect to login page
        try:
            # Wait for the login page to load and check for a login form or specific element
            login_form = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.ID, "login-form"))  # Replace with actual login form ID or element
            )
            # Assert that the login form is displayed
            self.assertTrue(login_form.is_displayed(), "Login form is not displayed.")
        except TimeoutException:
            self.fail("Login page did not load as expected.")

    def tearDown(self):
        # Close the browser
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()
```
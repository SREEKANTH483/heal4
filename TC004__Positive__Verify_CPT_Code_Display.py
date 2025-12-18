```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import unittest

class TestCPTCodeDisplay(unittest.TestCase):
    def setUp(self):
        # Setup ChromeDriver
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)  # Implicit wait for 10 seconds
        self.base_url = "http://example.com"  # Replace with the actual URL of the application

    def test_verify_cpt_code_display(self):
        driver = self.driver
        driver.get(self.base_url)

        # Step 2: Enter username/password
        driver.find_element(By.ID, "username").send_keys("user4")
        driver.find_element(By.ID, "password").send_keys("pass4")

        # Step 3: Click Login
        driver.find_element(By.ID, "loginButton").click()

        # Step 4: Navigate to Dashboard
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "dashboard"))
        )

        # Step 5: Verify CPT code displayed for each item
        recent_activities = driver.find_elements(By.CLASS_NAME, "recent-activity-item")
        for activity in recent_activities:
            cpt_code = activity.find_element(By.CLASS_NAME, "cpt-code")
            self.assertTrue(cpt_code.is_displayed(), "CPT code is not displayed for an activity item")

        # Step 6: Logout
        driver.find_element(By.ID, "logoutButton").click()

        # Verify user is redirected to login page
        try:
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.ID, "loginButton"))
            )
        except TimeoutException:
            self.fail("Logout failed, login button not found")

    def tearDown(self):
        # Close the browser
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()
```
```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import unittest

class TestViewFullDetailsOfRecentActivity(unittest.TestCase):
    def setUp(self):
        # Setup ChromeDriver
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)  # Implicit wait for 10 seconds
        self.base_url = "http://example.com"  # Replace with the actual URL of the application

    def test_view_full_details_of_recent_activity(self):
        driver = self.driver
        wait = WebDriverWait(driver, 10)  # Explicit wait for 10 seconds

        # Step 1: Open application
        driver.get(self.base_url)

        # Step 2: Enter username/password
        username_field = wait.until(EC.presence_of_element_located((By.ID, "username")))
        password_field = driver.find_element(By.ID, "password")
        username_field.send_keys("user2")
        password_field.send_keys("pass2")

        # Step 3: Click Login
        login_button = driver.find_element(By.ID, "loginButton")
        login_button.click()

        # Step 4: Navigate to Dashboard
        # Assuming the dashboard is the landing page post-login

        # Step 5: Click on a recent activity item
        recent_activity_item = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".recent-activity-item")))
        recent_activity_item.click()

        # Step 6: Verify full details displayed
        try:
            full_details = wait.until(EC.presence_of_element_located((By.ID, "fullDetails")))
            self.assertTrue(full_details.is_displayed(), "Full details are not displayed")
        except TimeoutException:
            self.fail("Full details did not load in time")

        # Step 7: Logout
        logout_button = wait.until(EC.element_to_be_clickable((By.ID, "logoutButton")))
        logout_button.click()

        # Verify user redirected to login
        try:
            login_page = wait.until(EC.presence_of_element_located((By.ID, "loginPage")))
            self.assertTrue(login_page.is_displayed(), "User is not redirected to login page after logout")
        except TimeoutException:
            self.fail("Login page did not load in time after logout")

    def tearDown(self):
        # Teardown ChromeDriver
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()
```
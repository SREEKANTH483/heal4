```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import unittest

class TestMaximumRecentActivities(unittest.TestCase):

    def setUp(self):
        # Setup ChromeDriver
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)  # Implicit wait for 10 seconds
        self.base_url = "http://example.com"  # Replace with the actual URL of the application

    def test_maximum_recent_activities(self):
        driver = self.driver
        wait = WebDriverWait(driver, 10)  # Explicit wait for 10 seconds

        # Step 1: Open application
        driver.get(self.base_url)

        # Step 2: Enter username/password
        username_input = wait.until(EC.visibility_of_element_located((By.ID, "username")))
        password_input = wait.until(EC.visibility_of_element_located((By.ID, "password")))
        username_input.send_keys("user7")
        password_input.send_keys("pass7")

        # Step 3: Click Login
        login_button = wait.until(EC.element_to_be_clickable((By.ID, "loginButton")))
        login_button.click()

        # Step 4: Navigate to Dashboard
        dashboard_link = wait.until(EC.element_to_be_clickable((By.ID, "dashboardLink")))
        dashboard_link.click()

        # Step 5: Verify maximum of 5 activities displayed
        activities = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "activity-item")))
        self.assertLessEqual(len(activities), 5, "More than 5 recent activities are displayed")

        # Step 6: Logout
        logout_button = wait.until(EC.element_to_be_clickable((By.ID, "logoutButton")))
        logout_button.click()

        # Verify user is redirected to login page
        login_page = wait.until(EC.visibility_of_element_located((By.ID, "loginPage")))
        self.assertTrue(login_page.is_displayed(), "User is not redirected to login page after logout")

    def tearDown(self):
        # Teardown ChromeDriver
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()
```
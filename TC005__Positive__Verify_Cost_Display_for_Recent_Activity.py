```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import TimeoutException
import time

class TestVerifyCostDisplayForRecentActivity:
    def setup_method(self):
        # Setup ChromeDriver
        self.service = Service('path/to/chromedriver')  # Update path as necessary
        self.driver = webdriver.Chrome(service=self.service)
        self.driver.maximize_window()
        self.wait = WebDriverWait(self.driver, 10)

    def teardown_method(self):
        # Teardown the driver
        self.driver.quit()

    def test_verify_cost_display_for_recent_activity(self):
        # Test Case ID: TC005
        # Title: [Positive] Verify Cost Display for Recent Activity

        # Step 1: Open application
        self.driver.get('http://example.com')  # Replace with the actual URL

        # Step 2: Enter username/password
        username_field = self.wait.until(EC.presence_of_element_located((By.ID, 'username')))
        password_field = self.wait.until(EC.presence_of_element_located((By.ID, 'password')))
        username_field.send_keys('user5')
        password_field.send_keys('pass5')

        # Step 3: Click Login
        login_button = self.wait.until(EC.element_to_be_clickable((By.ID, 'loginButton')))
        login_button.click()

        # Step 4: Navigate to Dashboard
        dashboard_link = self.wait.until(EC.element_to_be_clickable((By.ID, 'dashboardLink')))
        dashboard_link.click()

        # Step 5: Verify cost displayed for each item
        recent_activity_items = self.wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, 'recent-activity-item')))
        for item in recent_activity_items:
            cost_element = item.find_element(By.CLASS_NAME, 'cost')
            assert cost_element.is_displayed(), "Cost is not displayed for a recent activity item"

        # Step 6: Logout
        logout_button = self.wait.until(EC.element_to_be_clickable((By.ID, 'logoutButton')))
        logout_button.click()

        # Verify user is redirected to login page
        try:
            self.wait.until(EC.presence_of_element_located((By.ID, 'loginButton')))
        except TimeoutException:
            assert False, "User was not redirected to login page after logout"

if __name__ == "__main__":
    test = TestVerifyCostDisplayForRecentActivity()
    test.setup_method()
    try:
        test.test_verify_cost_display_for_recent_activity()
    finally:
        test.teardown_method()
```
```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import unittest

class TestViewNonExistentActivity(unittest.TestCase):

    def setUp(self):
        # Initialize the Chrome driver
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)  # Implicit wait for 10 seconds

    def test_view_non_existent_activity(self):
        driver = self.driver
        wait = WebDriverWait(driver, 10)

        # Step 1: Open application
        driver.get("http://example.com")

        # Step 2: Enter username/password
        username_field = wait.until(EC.presence_of_element_located((By.ID, "username")))
        password_field = driver.find_element(By.ID, "password")
        username_field.send_keys("user6")
        password_field.send_keys("pass6")

        # Step 3: Click Login
        login_button = driver.find_element(By.ID, "loginButton")
        login_button.click()

        # Step 4: Navigate to Dashboard
        try:
            dashboard_link = wait.until(EC.presence_of_element_located((By.ID, "dashboardLink")))
            dashboard_link.click()
        except TimeoutException:
            self.fail("Dashboard link not found or not clickable")

        # Step 5: Attempt to click on non-existent activity
        try:
            non_existent_activity = wait.until(EC.presence_of_element_located((By.ID, "nonExistentActivity")))
            non_existent_activity.click()
        except TimeoutException:
            pass  # Expected behavior, as the activity does not exist

        # Step 6: Verify error message displayed
        try:
            error_message = wait.until(EC.presence_of_element_located((By.ID, "errorMessage")))
            self.assertTrue("Activity does not exist" in error_message.text, "Error message not displayed as expected")
        except TimeoutException:
            self.fail("Error message not displayed")

        # Step 7: Logout
        try:
            logout_button = wait.until(EC.presence_of_element_located((By.ID, "logoutButton")))
            logout_button.click()
            wait.until(EC.presence_of_element_located((By.ID, "loginButton")))
        except TimeoutException:
            self.fail("Logout failed or login page not displayed after logout")

    def tearDown(self):
        # Close the browser window
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()
```
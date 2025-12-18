```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import unittest

class TestNoActivityMessage(unittest.TestCase):
    def setUp(self):
        # Setup ChromeDriver
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)
        self.base_url = "http://example.com"  # Replace with the actual URL of the application

    def test_display_helpful_message_no_activity(self):
        driver = self.driver
        wait = WebDriverWait(driver, 10)
        
        # Step 1: Open application
        driver.get(self.base_url)
        
        # Step 2: Enter username/password
        username_input = wait.until(EC.visibility_of_element_located((By.NAME, "username")))
        password_input = driver.find_element(By.NAME, "password")
        username_input.send_keys("user3")
        password_input.send_keys("pass3")
        
        # Step 3: Click Login
        login_button = driver.find_element(By.NAME, "login")
        login_button.click()
        
        # Step 4: Navigate to Dashboard
        dashboard_link = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Dashboard")))
        dashboard_link.click()
        
        # Step 5: Verify helpful message displayed
        try:
            helpful_message = wait.until(EC.visibility_of_element_located((By.ID, "helpfulMessage")))
            self.assertIn("No recent activity. Create an estimate", helpful_message.text)
            create_estimate_link = helpful_message.find_element(By.LINK_TEXT, "Create an estimate")
            self.assertTrue(create_estimate_link.is_displayed())
        except TimeoutException:
            self.fail("Helpful message not displayed or incorrect")
        
        # Step 6: Logout
        logout_button = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Logout")))
        logout_button.click()
        
        # Verify user is redirected to login page
        login_page_title = wait.until(EC.title_contains("Login"))
        self.assertTrue(login_page_title)

    def tearDown(self):
        # Close the browser
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()
```
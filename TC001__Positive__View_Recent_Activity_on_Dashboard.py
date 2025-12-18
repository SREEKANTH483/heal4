
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import unittest

class TestViewRecentActivityOnDashboard(unittest.TestCase):

    def setUp(self):
        # Setup ChromeDriver
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)  # Implicit wait for 10 seconds
        self.base_url = "http://example.com"  # Replace with the actual URL of the application

    def test_view_recent_activity_on_dashboard(self):
        driver = self.driver
        wait = WebDriverWait(driver, 10)  # Explicit wait for 10 seconds

        # Step 1: Open application
        driver.get(self.base_url)

        # Step 2: Enter username/password
        username_field = wait.until(EC.presence_of_element_located((By.ID, "username")))
        password_field = wait.until(EC.presence_of_element_located((By.ID, "password")))
        username_field.send_keys("user1")
        password_field.send_keys("pass1")

        # Step 3: Click Login
        login_button = wait.until(EC.element_to_be_clickable((By.ID, "loginButton")))
        login_button.click()

        # Step 4: Navigate to Dashboard
        dashboard_link = wait.until(EC.element_to_be_clickable((By.ID, "dashboardLink")))
        dashboard_link.click()

        # Step 5: Verify recent activity displayed
        try:
            recent_activity_section = wait.until(EC.presence_of_element_located((By.ID, "recentActivity")))
            estimates = recent_activity_section.find_elements(By.CLASS_NAME, "estimate")
            claims = recent_activity_section.find_elements(By.CLASS_NAME, "claim")
            self.assertTrue(estimates or claims, "No recent estimates or claims displayed")
        except TimeoutException:
            self.fail("Recent activity section not found on the dashboard")

        # Step 6: Logout
        logout_button = wait.until(EC.element_to_be_clickable((By.ID, "logoutButton")))
        logout_button.click()

        # Verify user is redirected to login page
        login_page = wait.until(EC.presence_of_element_located((By.ID, "loginPage")))
        self.assertTrue(login_page.is_displayed(), "User not redirected to login page after logout")

    def tearDown(self):
        # Close the browser
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()

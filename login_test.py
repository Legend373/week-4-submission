"""
Automated Testing with AI
Framework: Selenium WebDriver + AI-powered Test Suggestions
Task: Automate login page tests for valid and invalid credentials
Author: [Your Name]
Date: [YYYY-MM-DD]
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys
import time

# --- Setup Chrome WebDriver ---
chrome_options = Options()
chrome_options.add_argument("--start-maximized")
service = Service("path/to/chromedriver")  # Replace with your ChromeDriver path
driver = webdriver.Chrome(service=service, options=chrome_options)

# --- Test Data ---
test_cases = [
    {"username": "valid_user", "password": "valid_pass", "expected": "success"},
    {"username": "invalid_user", "password": "wrong_pass", "expected": "failure"}
]

results = []

# --- Test Execution ---
driver.get("https://example.com/login")  # Replace with actual login URL
time.sleep(2)  # Wait for page load

for case in test_cases:
    driver.find_element(By.ID, "username").clear()
    driver.find_element(By.ID, "username").send_keys(case["username"])
    driver.find_element(By.ID, "password").clear()
    driver.find_element(By.ID, "password").send_keys(case["password"])
    driver.find_element(By.ID, "login-btn").click()
    time.sleep(2)  # Wait for login response

    # Simple validation
    if case["expected"] == "success":
        success = driver.current_url != "https://example.com/login"
    else:
        success = driver.find_element(By.ID, "error-msg").is_displayed()

    results.append({"case": case, "result": "PASS" if success else "FAIL"})

# --- Capture Screenshot ---
driver.save_screenshot("login_test_results.png")

driver.quit()

# --- Display Test Results ---
for r in results:
    print(r)

# --- Analysis (200 Words) ---
"""
AI enhances automated testing in several ways. Firstly, AI-powered frameworks
like Testim.io or AI plugins for Selenium IDE can generate robust test scenarios by 
analyzing application workflows, reducing the risk of missing edge cases that manual 
testers might overlook. For instance, the login page test can automatically include
variations in valid and invalid credentials, as well as boundary inputs. Secondly, 
AI can adapt test execution dynamically, detecting UI changes and updating locators or 
expected results without manual intervention. This improves test coverage and reliability,
particularly for complex applications with frequent updates. Additionally, AI-driven analytics 
identify patterns in failures, prioritize high-risk areas, and optimize regression tests, further 
increasing efficiency. Compared to manual testing, AI reduces human error, accelerates test cycles, 
and ensures that more scenarios are consistently tested across releases, leading to faster and more 
confident deployment of software.
 """
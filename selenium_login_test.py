import os
import random
import string
import time
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

load_dotenv(dotenv_path='.env')


def generate_random_email():
    username_length = random.randint(5, 10)
    username = ''.join(random.choices(string.ascii_lowercase + string.digits, k=username_length))
    domains = ['gmail.com', 'yahoo.com', 'outlook.com', 'example.com', 'test.com']
    domain = random.choice(domains)
    return f"{username}@{domain}"


def generate_random_password():
    password_length = random.randint(8, 16)
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choices(characters, k=password_length))
    return password


def main():
    base_url = os.getenv('APP_URL', 'http://127.0.0.1:8000/')
    
    if not base_url.endswith('/'):
        base_url += '/'
    login_url = f"{base_url}login"

    random_email = generate_random_email()
    random_password = generate_random_password()

    print(f"Generated Email: {random_email}")
    print(f"Generated Password: {random_password}")
    print(f"Opening login page: {login_url}")

    chrome_options = Options()
   
    driver = webdriver.Chrome(options=chrome_options)

    try:
        driver.get(login_url)
        print("Login page loaded successfully.")

        wait = WebDriverWait(driver, 10)
        email_field = wait.until(EC.presence_of_element_located((By.ID, "email")))

        password_field = driver.find_element(By.ID, "password")

        email_field.clear()
        email_field.send_keys(random_email)
        print(f"Filled email field with: {random_email}")

        password_field.clear()
        password_field.send_keys(random_password)
        print(f"Filled password field with: {random_password}")

        print("Waiting 3 seconds to display the filled form...")
        time.sleep(3)

        print("Automation completed successfully!")

    except Exception as e:
        print(f"An error occurred: {e}")

    finally:
        driver.quit()
        print("Browser closed. Script finished.")


if __name__ == "__main__":
    main()

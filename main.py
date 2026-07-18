import time
from operator import contains

from selenium import webdriver
from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


USERNAME = "maryamkumble@gmail.com"
PASSWORD = "vsgRBLZDkfOLXcX_"
SIMILAR_ACCOUNT = "chefsteps"
BASE_URL = "https://app.100daysofpython.dev/services/share-a-naan"
LOGIN_URL = f"{BASE_URL}/login"


class NaanFollower:
    def __init__(self):
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_experimental_option("detach", True)
        self.driver = webdriver.Chrome(options=chrome_options)

    def login(self):
        self.driver.get(LOGIN_URL)

        username_button = self.driver.find_element(By.ID,"username")
        username_button.send_keys(USERNAME)

        password_button = self.driver.find_element(By.ID, "password")
        password_button.send_keys(PASSWORD)

        login_button = self.driver.find_element(By.CLASS_NAME, "naan-btn-primary")
        login_button.click()

        naan_popup_dismiss_button = self.driver.find_element(By.XPATH,'//*[@id="popup-save-login"]/div/div[2]')
        naan_popup_dismiss_button.click()

        naan_popup_dismiss_button_2 = self.driver.find_element(By.XPATH, '//*[@id="popup-notifications"]/div/button[2]')
        naan_popup_dismiss_button_2.click()

    def find_followers(self):
        self.driver.get(f"{BASE_URL}/u/{SIMILAR_ACCOUNT}/")\

        followers_button = self.driver.find_element(By.CLASS_NAME, "naan-followers-link")
        followers_button.click()
        scroll = self.driver.find_element(By.CLASS_NAME, "followers-scroll")
        last_height = self.driver.execute_script("return arguments[0].scrollHeight;", scroll)


        while True:
            followers = self.driver.find_elements(By.CLASS_NAME, "naan-follower-row")
            print(len(followers))
            if followers:
                self.follow(followers)

            self.driver.execute_script("""
                                    arguments[0].scrollTop = arguments[0].scrollHeight;
                                """, scroll)
            time.sleep(1)
            new_height = self.driver.execute_script("return arguments[0].scrollHeight;", scroll)


            if new_height == last_height:
                print("Reached the end of the follower list.")
                break

            last_height = new_height




    def follow(self,followers):


        for follower in followers:

            follow_button = follower.find_element(By.TAG_NAME, "button")

            if follow_button.text == "Follow":

                follow_button.click()
                time.sleep(1)



naan_obj = NaanFollower()
naan_obj.login()
naan_obj.find_followers()



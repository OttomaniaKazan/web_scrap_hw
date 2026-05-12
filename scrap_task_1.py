from time import sleep

from selenium.webdriver import Chrome, ChromeOptions, Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

KEYWORDS = ['дизайн', 'фото', 'web', 'python']

def scrap_title_text_fresh_articles(keywords) -> None:
    browser = Chrome()
    browser.get('https://habr.com/ru/articles/')
    sleep(5)
    articles_list = browser.find_elements(By.CSS_SELECTOR, 'div.article-formatted-body')

    articles_with_keywords = []
    for article in articles_list:
        for keyword in keywords:
            if keyword in article.text:
                articles_with_keywords.append(article.text.strip())

    if not articles_with_keywords:
        print('Статей с ключевыми словами не найдено')
    else:
        for article in articles_with_keywords:
            print(article)
            print('-' * 20)
            print()
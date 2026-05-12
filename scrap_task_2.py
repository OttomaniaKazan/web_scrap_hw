from time import sleep

from selenium.webdriver import Chrome, ChromeOptions, Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

KEYWORDS = ['дизайн', 'фото', 'web', 'python']

def wait_element(browser, delay=5, by=By.CSS_SELECTOR, value=None) -> str:
    return WebDriverWait(browser, delay).until(
        EC.presence_of_element_located((by, value))
    )


def get_link_list(browser) -> list:
    browser.get('https://habr.com/ru/articles/')
    sleep(5)

    articles_block = browser.find_element(By.CSS_SELECTOR, 'div.tm-articles-list')
    article_list = articles_block.find_elements(By.CSS_SELECTOR, 'div.tm-misprint-area')

    links = []
    for article in article_list:
        link_div = wait_element(article, value='h2.tm-title.tm-title_h2')
        link = link_div.find_element(By.CSS_SELECTOR, 'a').get_attribute('href')
        links.append(link)

    return links

def print_article_with_keywords(keywords) -> None:
    
    browser = Chrome()

    articles_with_keywords = []
    for link in get_link_list(browser):
        browser.get(link)
        sleep(5)

        article = wait_element(browser, value='div.article-body')
        for keyword in KEYWORDS:
            if keyword in article.text:
                articles_with_keywords.append(article.text.strip())

    if not articles_with_keywords:
        print('Статей с ключевыми словами не найдено')
    else:
        print(article.text.strip())
        print('-' * 80)
        print()
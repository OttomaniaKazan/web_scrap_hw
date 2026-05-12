from scrap_task_1 import scrap_title_text_fresh_articles
from scrap_task_2 import print_article_with_keywords

KEYWORDS = ['дизайн', 'фото', 'web', 'python']

if __name__ == '__main__':
    scrap_title_text_fresh_articles(KEYWORDS)
    print_article_with_keywords(KEYWORDS)
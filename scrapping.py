from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By
from pprint import pprint

KEYWORDS = ['дизайн', 'фото', 'web', 'python']
parsed_data = []
driver = Chrome()
driver.get('https://habr.com/ru/articles/')
article_block = driver.find_element(By.CSS_SELECTOR, 'div.tm-articles-list')
article_list = article_block.find_elements(By.CSS_SELECTOR, 'article.tm-articles-list__item')
links = []

for article in article_list:
    div_with_link = article.find_element(By.CSS_SELECTOR, 'a.tm-title__link')
    link = div_with_link.get_attribute('href')
    links.append(link)
    preview_text = article.find_element(By.CSS_SELECTOR,
                                        'div.article-formatted-body.article-formatted-body.article-formatted-body_version-2').text.strip()
    date = article.find_element(By.CSS_SELECTOR, 'time').get_attribute('datetime')
    title = article.find_element(By.CSS_SELECTOR, 'h2').text.strip()
    parsed_data.append({'title': title, 'date': date, 'preview_text': preview_text, 'link': link})

for item in parsed_data:
    driver.get(item['link'])
    text = driver.find_element(By.CSS_SELECTOR,
                               'div.article-formatted-body.article-formatted-body.article-formatted-body_version-2').text.strip()
    item['text'] = text
correct_parsed_data = []

for a in parsed_data:
    for b in KEYWORDS:
        if b in a['text'] or b in a['preview_text'] or b in a['title']:
            correct_parsed_data.append(a)

for a in correct_parsed_data:
    print(f"<{a['date']}> - <{a['title']}> - <{a['link']}>")

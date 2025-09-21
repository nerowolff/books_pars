import requests
from bs4 import BeautifulSoup
import time
import random
import pandas as pd

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 YaBrowser/25.8.0.0 Safari/537.36',
}

next_page = True
page_num = 1
books_data=[]
while next_page:

    url = f'https://books.toscrape.com/catalogue/page-{page_num}.html'

    def random_delay():
        delay = random.uniform(2,4)
        time.sleep(delay)

    random_delay()




    response = requests.get(url,headers=headers, timeout=20)

    if response.status_code == 200:

        soup = BeautifulSoup(response.text, 'lxml')

        ads = soup.find_all('article', {'class': 'product_pod'})

        for i, ad in enumerate (ads, 1):

            name_elem = ad.find('h3').find('a')

            name = name_elem.get('title') if name_elem else 'Без названия'

            link_elem = name_elem.get('href')

            if link_elem and name_elem:
                    
                link = 'https://books.toscrape.com/catalogue/' + link_elem

            else:

                link ='Ссылка не найдена'

            price_element = ad.find('p' ,{'class' : 'price_color'})

            price = price_element.text.strip().replace('Â', '') if price_element else 'Цена не найдена'

            rating_elem=ad.find('p')

            rating = rating_elem.get('class')[1] if rating_elem else 'Без рейтинга'

            books_data.append({'Название' : name,
                            'Цена' : price,
                            'Рейтинг' : rating,
                            'Ссылка' : link})
            

        next_but = soup.find('li', {'class' : 'next'})

        if next_but:
            print(f'страница {page_num} обработана')
            page_num+=1
        else:
            print('Обработана последняя страница')
            next_page = False 
            
            
            
if books_data:
                
    df = pd.DataFrame(books_data)
                
    df.to_excel('all_books.xlsx', index = False)
                
else:
    print('Нет данных для сохранения')
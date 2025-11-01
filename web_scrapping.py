# # Source: https://www.youtube.com/watch?v=bargNl2WeN4
# from bs4 import BeautifulSoup
# import requests
# url="https://www.scrapethissite.com/pages/forms/"
# page=requests.get(url)
# # 400 bad request
# soup=BeautifulSoup(page.text,"html.parser")
# # print(soup.prettify())
# # print(soup.find("p",class_="lead").text.strip())
# print(soup.find("th").text.strip())
# # https://www.youtube.com/watch?v=xjA1HjvmoMY


from bs4 import BeautifulSoup
import requests
import pandas as pd
url="https://en.wikipedia.org/wiki/List_of_largest_companies_in_the_United_States_by_revenue"
page=requests.get(url)
print(page)
soup=BeautifulSoup(page.text,"html.parser")
# print(soup)
table=soup.find_all("table",class_="wikitable sortable")[1]
# print(table)
world_titles=table.find_all("th")
world_table_titles=[title.text.strip() for title in world_titles]
# print(world_table_titles)
df=pd.DataFrame(columns=world_table_titles)
print(df)



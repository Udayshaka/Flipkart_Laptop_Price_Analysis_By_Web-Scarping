from module import scraping
import requests
obj=scraping()

df=obj.response()

df.to_csv("sample.csv",index=False)


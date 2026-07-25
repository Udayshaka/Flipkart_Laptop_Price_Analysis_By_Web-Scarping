import requests
from bs4 import BeautifulSoup
import time
import pandas as pd
import numpy as np

class scraping:

    header = {
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36"
    }

    def response(self):

        # Lists for scraped data
        title = []
        price = []
        original_price = []
        ratings = []
        processor = []
        ram = []
        os = []
        rom = []
        display = []
        warranty = []

        for i in range(1, 101):
            start = time.time()

            url = f"https://www.flipkart.com/search?q=laptops&page={i}"
            res = requests.get(url, headers=self.header)
            soup = BeautifulSoup(res.text, "html.parser")

            boxes = soup.find_all("div", class_="ZFwe0M row")

            for box in boxes:

                titles = box.find("div", class_="RG5Slk")
                prices = box.find("div", class_="hZ3P6w DeU9vF")
                original_prices = box.find("div", class_="kRYCnD gxR4EY")
                rating_tag = box.find("div", class_="MKiFS")
                features = box.find_all("li", class_="DTBslk")

                title.append(titles.text if titles else np.nan)
                price.append(prices.text if prices else np.nan)
                original_price.append(original_prices.text if original_prices else np.nan)
                ratings.append(rating_tag.text if rating_tag else np.nan)

                # Default values
                p = r = o = ro = d = w = np.nan

                for f in features:
                    text = f.text.lower()
                    if "processor" in text:
                        p = f.text
                    elif "ram" in text:
                        r = f.text
                    elif "operating system" in text:
                        o = f.text
                    elif "ssd" in text or "hdd" in text or "storage" in text:
                        ro = f.text
                    elif "display" in text:
                        d = f.text
                    elif "warranty" in text:
                        w = f.text

                processor.append(p)
                ram.append(r)
                os.append(o)
                rom.append(ro)
                display.append(d)
                warranty.append(w)

            time.sleep(3)
            end = time.time()
            print(f"Page {i} completed in {round(end - start, 2)} seconds ✅")

        df = pd.DataFrame({
            "title": title,
            "price": price,
            "original_price": original_price,
            "rating": ratings,
            "processor": processor,
            "ram": ram,
            "os": os,
            "rom": rom,
            "display": display,
            "warranty": warranty
        })

        return df

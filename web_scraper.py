import requests
from bs4 import BeautifulSoup
import csv

# Website URL
url = "https://books.toscrape.com/"

try
    # Send HTTP request
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    # Parse HTML content
    soup = BeautifulSoup(response.text, "html.parser")

    # Find all products
    products = soup.find_all("article", class_="product_pod")

    # Store extracted data
    data = []

    for product in products:
        # Extract title
        title = product.h3.a["title"]

        # Extract price
        price = product.find("p", class_="price_color").text

        # Add data to list
        data.append({
            "Title": title,
            "Price": price
        })

    # Save data into CSV file
    with open("scraped_data.csv", "w",
              newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=["Title", "Price"]
        )

        writer.writeheader()
        writer.writerows(data)

    print("Data scraped successfully!")
    print("Total products:", len(data))
    print("Data saved in scraped_data.csv")

    # Display extracted data
    for item in data:
        print("Title:", item["Title"])
        print("Price:", item["Price"])
        print("----------------------")

except requests.exceptions.RequestException as e:
    print("Website connection error:", e)
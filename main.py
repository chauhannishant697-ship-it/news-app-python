import requests 

query= input("Enter The Topic: ")
api= input("Enter Your API Key: ")

url= f"https://newsdata.io/api/1/latest?apikey={api}&q={query}"

r= requests.get(url)
data= r.json()
articles = data["results"]

for article in articles:
    print("Title: ", article["title"])
    print("Link: ", article["link"])
    print("_" * 50)


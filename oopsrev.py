import requests
apiurl="https://fakestoreapi.com/products"
response=requests.get(apiurl)
class fakestoreapiproduct:
    def __init__ (self,t,p,c):
        self.title=t
        self.price=p
        self.category=c
        print(f"{self.title} is cost of {self.price} in {self.category}category")
    data=response.json()
    for i in data:
        title=i["title"]
        price=i["price"]
        category=i["category"]
        fakestoreapiproduct(title,price,category)

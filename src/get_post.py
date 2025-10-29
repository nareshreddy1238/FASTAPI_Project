from fastapi import FastAPI, Form

# create instance for FastAPI class
app = FastAPI()

## 1. GET Method
# 1.1 home page: # by using app decorators
@app.get('/')
def index():
    return "Hello World"

# 1.2 create another pages
@app.get('/property')
def property():
    return "This is property page"

# 1.3 dict values
@app.get('/movies')
def movies():
    return {'movies list': {'movie1','movie2'}}

# 1.4 path parameters
@app.get('/pages/{id}')
def pages(id):
    return f'This is page {id}'

# 1.5 path parameters with data type
@app.get('/country_code/{code}')
def country_code(code: int):
    return f'Country Code is {code}'

# 1.6 path parameters with data type
@app.get('/country/{country_name}')
def country(country_name: str):
    return f'Country Name is {country_name}'

# 1.7 swagger ui -> docs or redoc: another set of doc

# 1.8 ordering of routes
@app.get('/user/admin')
def admin():
    return {'This is admin page'}

@app.get('/user/{username}')
def users(username):
    return {f'This is a users page for {username}'}

# 1.9 query parameters: /products?id=99&price=200
@app.get('/products')
def products(id, price):
    return {f'Product with an id: {id} and {price}'}

# 1.11 passing default values to query parameters: /prod
@app.get('/prod')
def products(id: int =1, price: int =0):
    return {f'Product with an id: {id} and {price}'}


# 1.12 path & query parameters simultaneously: /profile/2/comments?comment_id=20
@app.get('/profile/{user_id}/comments')
def profile(user_id: int, comment_id:int):
    return {f'Profile page for user with user id {user_id} and comment with {comment_id}'}

# 1.13 Required Query Parameter
@app.get('/prods')
def products(id: int = None, price: int = None):
    return {f'Product with an id: {id} and {price}'}

#--------------------------------------------------------------------------------------------------------------------
## 2. POST

# 2.1 Pydantic Models with Request Body
from pydantic import BaseModel, Field, HttpUrl
from typing import List, Set
from uuid import UUID
from datetime import date, datetime, time, timedelta


@app.post('/login')
def login(username:str = Form(...), password: str = Form(...)):
    return {"username": username}

# 2.11 Time
class Event(BaseModel):
    event_id : UUID
    start_date : date
    start_time: datetime
    end_time: datetime
    repeat_time: time
    execute_after: timedelta

@app.post('/addevent')
def addevent(event: Event):
    return event

# 2.2 Pydantic Model Class
class Profile(BaseModel):
    name: str
    email: str
    age: int

@app.post('/adduser')
def adduser(profile: Profile):
    return profile

class Image(BaseModel):
    url: HttpUrl
    name: str

# 2.3 Passing Path & Query Parameters to request
# 2.5 define metadata of Field
# 2.6 nested Python DataTypes
# 2.10 Field example data
class Product(BaseModel):
    name: str = Field(example="phone")
    price: int = Field(title="Price of the item",
                       description="This would be price of the Product",
                       gt=0)
    discount: int = Field(10)
    discounted_price: float = Field(90)
    # tags: list = []
    # tags: List[str] = []
    tags : Set[str] = Field(example="[electronics,phones]")
    # 2.6 nesting pydantic models list or set: unique
    # image: Image
    # 2.7 deeply nested list models: images
    image: List[Image]

    # 2.8 providing example data
    # class Config:
    #     json_schema_extra = {
    #         "example" : {
    #             "name":"Phone",
    #             "price":100,
    #             "discount":10,
    #             "discounted_price":0,
    #             "tags": ["Electronics", "computers"],
    #             "image": [
    #                 {"url":"http://google.com",
    #                  "name":"phone image"},
    #                 {"url":"http://pnr.com",
    #                  "name":"phone image site"}
    #             ]
    #         }
    #     }


class Offer(BaseModel):
    name: str
    description: str
    price: float
    products: List[Product]

# 2.4 passing multiple models
class User(BaseModel):
    name: str
    email: str

@app.post('/purchase')
def purchase(user: User, product: Product):
    return {'user': user, 'product': product }


@app.post('/addproduct/{product_id}')
def addproduct(product: Product, product_id: int, category: str):
    product.discounted_price = product.price - (product.price * product.discount)/100
    return {"product_id": product_id, "product": product, "category": category}


@app.post('/addoffer')
def addoffer(offer: Offer):
    return {offer}


#--------------------------------------------------------------------------------------------------------------------------------#
## 3. SQL Alchemy -> Python SQL Tool Kit (ORM: object Relation Mapper: Tables -> Classes, Rows -> Objects)

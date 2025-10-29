from fastapi import FastAPI
from .database import engine
from .import models
from .routers import product, seller, login, user

app = FastAPI(
    title="Products API",
    description="Product and Sellers Details available in our wite ",
    terms_of_service="http://www.google.com",
    contact={
        "Developer name": "Naresh Reddy Palugulla",
        "Website":"http://www.google.com",
        "email": "demo@gmail.com"
    },
    license_info={
        'name':"Licence Info",
        "url":"http://www.google.com"
    },
    docs_url="/products.dev.com", redoc_url=None
)

app.include_router(product.router)
app.include_router(seller.router)
app.include_router(login.router)
app.include_router(user.router)

models.Base.metadata.create_all(engine)









from fastapi import FastAPI
import uvicorn

# Импорты роутеров
from fastapiglovo.mysite.api.users import user_router
from fastapiglovo.mysite.api.store import store_router
from fastapiglovo.mysite.api.product import product_router
from fastapiglovo.mysite.api.order import order_router
from fastapiglovo.mysite.api.review import review_router
from fastapiglovo.mysite.api.courier import courier_router


from fastapiglovo.mysite.admin.setup import setup_admin

app = FastAPI(title="yman")

app.include_router(user_router, prefix="/users", tags=["users"])
app.include_router(store_router, prefix="/stores", tags=["stores"])
app.include_router(product_router, prefix="/products", tags=["products"])
app.include_router(order_router, prefix="/orders", tags=["orders"])
app.include_router(review_router, prefix="/reviews", tags=["reviews"])
app.include_router(courier_router, prefix="/couriers", tags=["couriers"])

setup_admin(app)

if __name__ == '__main__':
    uvicorn.run(app, host="127.0.0.1", port=8000)
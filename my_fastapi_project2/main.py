from fastapi import FastAPI
from routers import product, category

app = FastAPI(title="Project Second")

app.include_router(product.router, prefix="/products", tags=["Products"])
app.include_router(category.router, prefix="/categories", tags=["Categories"])



from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def get_products():
    return {"project": "one", "products": ['Laptop', 'Phone']}



@router.get("/{product_id}")
def get_product(product_id: int):
    return {"project": "one", "product_id": product_id}



from fastapi import APIRouter

router = APIRouter()



@router.get("/")
def get_categories():
    return {"project": "one", "categories": ["Tech", "Fashion"]}



@router.get("/{category_id}")
def get_category(category_id: int):
    return {"project": "one", "category_id": category_id}




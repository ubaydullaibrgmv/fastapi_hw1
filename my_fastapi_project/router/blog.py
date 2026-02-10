from fastapi import APIRouter
router = APIRouter()


@router.get("/")
def get_posts():
    return {"message": "Hamma Blog Postlar"}


@router.get("/{post_id}")
def get_post(post_id: int):
    return {"p_id": post_id}



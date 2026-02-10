from fastapi import APIRouter
router = APIRouter()


@router.get("/views")
def get_views():
    return {"views": 120}


@router.get("/stats")
def get_stats():
    return {"stats": "Analytics data"}

from fastapi import FastAPI
from router import blog, analytics



app = FastAPI(title="First Project")


app.include_router( blog.router, prefix="/blog", tags=[ "Blog" ] )
app.include_router(analytics.router, prefix="/analytics", tags=[ "Analytics" ])


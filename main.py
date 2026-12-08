from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")
posts: list[dict] = [
    {
        "id": 1,
        "author": "Rajesh Yadav",
        "title": "Fastapi is Awesome!",
        "content": "This Framework is really easy to use and super fast",
        "date_posted": "December 23,2026",
    },
    {
        "id": 2,
        "author": "RaMesh Yadav",
        "title": "Python is great for web Development",
        "content": "Python is a great language for web Development and fastapi make it very easy.",
        "date_posted": "December 25,2026",
    },
]


@app.get("/", include_in_schema=False)
@app.get("/posts", include_in_schema=False)
def home(request: Request):
    return templates.TemplateResponse(
        request,
        "home.html",
        {"posts": posts, "title": "Home"},
    )


@app.get("/api/posts")
def get_posts():
    return posts

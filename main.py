from fastapi import FastAPI

app = FastAPI()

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


@app.get("/")
def home():
    return {"message": "hello world!"}


@app.get("/api/posts")
def get_posts():
    return posts

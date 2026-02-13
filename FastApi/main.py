from fastapi import Body, FastAPI 
from pydantic import BaseModel

app = FastAPI()
posts= [{"id": 1, "title": "My first post", "content": "This is my first post content", "votes": 0},
{"id": 2, "title": "My second post", "content": "This is my second post content", "votes": 0},
{"id": 3, "title": "My third post", "content": "This is my third post content", "votes": 0}
]
idCounter: int = 3

def find_post(id):
    print("Inside find post function")
    for post in posts:
        if post["id"] == id:
            return post
    
class Post(BaseModel):
    title: str
    content: str
    votes: int = 0

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/posts")
async def get_posts():
    return{"data": posts}

@app.post("/createpost")
async def create_post(post: Post):
    global idCounter
    temp_post = post.model_dump()
    temp_post["id"] = idCounter + 1
    idCounter += 1
    posts.append(temp_post)
    return{
        "message": "Post created successfully",
        
        "title": post.title,
        "content": post.content,
        "votes": post.votes
    }

@app.get("/posts/{id}")
async def get_post(id:int):
    print("Inside get post function")
    post  = find_post(id)
    print(post) 
    if not post:
        return {"message": "Post not found"}
    return {"data": post}



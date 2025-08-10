
# pip install fastapi
# pip install uvicorn

from fastapi import FastAPI

app = FastAPI()

#decorator
@app.get("/manish/")
#def add(a : int,b: int):
 #   return a+b

def subtract(a : int,b: int):
    return a-b


print(subtract(8,5))

# to run the file execute below on terminal
# uvicorn test:app --reload

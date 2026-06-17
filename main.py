from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home_page():
    return {"message": "Welcome to the FastAPI application!"}

@app.get("/print_name")
def print_my_name(user_input:str):
    return{
        "my_name_is": "Manik Rana"
    }

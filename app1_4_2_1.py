from fastapi import FastAPI
from models import User, Feedback

app = FastAPI()

user = User(name="Artur Dvoretsky", id=1)

feedbacks = []

@app.get("/users")
async def get_user():
    # возвращает данные пользователя (задание 1.4)
    return user

@app.post("/feedback")
async def create_feedback(feedback: Feedback):
    # принимает отзыв, сохраняет и отвечает благодарностью (задание 2.1)"""
    feedbacks.append(feedback)
    return {"message": f"Feedback received. Thank you, {feedback.name}."}
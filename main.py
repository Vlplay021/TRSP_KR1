from fastapi import FastAPI, HTTPException
from models import User, Feedback, CalculateRequest, UserAge, FeedbackAdvanced

app = FastAPI(title="FastAPI Контрольная работа №1", description="Задания 1.3 – 2.2")

# Данные для 1.4
demo_user = User(name="Артур Дворецкий", id=1)

# Хранилища отзывов
feedbacks = []               # для 2.1
advanced_feedbacks = []      # для 2.2

@app.get("/")
async def root():
    return {
        "message": "Основное приложение (задания 1.3–2.2)",
        "endpoints": {
            "POST /calculate": "сумма двух чисел",
            "GET /users": "данные пользователя (1.4)",
            "POST /user": "проверка совершеннолетия (1.5)",
            "POST /feedback": "простой отзыв (2.1)",
            "POST /feedback_secure": "отзыв с валидацией (2.2)"
        }
    }

# 1.3*
@app.post("/calculate")
async def calculate(data: CalculateRequest):
    result = data.num1 + data.num2
    return {"result": result}

# 1.4
@app.get("/users")
async def get_user():
    return demo_user

# 1.5*
@app.post("/user")
async def check_adult(user: UserAge):
    is_adult = user.age >= 18
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": is_adult
    }

# 2.1
@app.post("/feedback")
async def create_feedback(feedback: Feedback):
    feedbacks.append(feedback)
    return {"message": f"Feedback received. Thank you, {feedback.name}."}

# 2.2*
@app.post("/feedback_secure")
async def create_feedback_secure(feedback: FeedbackAdvanced):
    advanced_feedbacks.append(feedback)
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}
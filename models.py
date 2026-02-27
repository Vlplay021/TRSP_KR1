from pydantic import BaseModel, Field, field_validator

# Задание 1.4
class User(BaseModel):
    name: str
    id: int

# Задание 2.1
class Feedback(BaseModel):
    name: str
    message: str

# Задание 1.3*
class CalculateRequest(BaseModel):
    num1: float
    num2: float

# Задание 1.5*
class UserAge(BaseModel):
    name: str
    age: int

# Задание 2.2*
class FeedbackAdvanced(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    message: str = Field(..., min_length=10, max_length=500)

    @field_validator('message')
    def check_bad_words(cls, v):
        bad_words = ['кринж', 'рофл', 'вайб']
        lower_v = v.lower()
        for word in bad_words:
            if word in lower_v:
                raise ValueError('Использование недопустимых слов')
        return v
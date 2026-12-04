from fastapi import FastAPI
from pydantic import BaseModel


class QuestionCreate(BaseModel):
    topic: str
    text: str


app = FastAPI(
    title="Interview Prep bot",
    description="API для технического собеседованиям",
    version="0.1.0",
)


@app.get("/")
def root():
    return {"message": "Interview Prep Bot API is running!"}


@app.get("/about")
def about():
    return {"info": "Меня зовут Амин, \
я создал этот АРІ для подготовки к собеседованиям."}


questions = [
    {"id": 1, "topic": "python", "text": "Что такое GIL?"},
    {"id": 2, "topic": "python", "text": "Чем list отличается от tuple?"},
    {"id": 3, "topic": "sql", "text": "Что такое индекс?"},
    {"id": 4, "topic": "fastapi", "text": "Что такое Dependency Injection?"},
]


@app.get("/questions/{question_id}")
def get_question(question_id: int):
    for q in questions:
        if q["id"] == question_id:
            return q
        return {"error": "question not found!"}


@app.get("/questions")
def get_questions(topic: str | None, limit: int = 10) -> list[dict]:
    db = questions
    if topic:
        db = [q for q in db if q["topic"] == topic]
    return db[:limit]


@app.get("/questions/{question_id}/answers")
def get_answers(question_id: str | None, limit: int = 5) -> dict:
    answers = {"qwestion_id": question_id, "limit": limit, "answer": []}
    return answers


@app.post("/questions", status_code=201)
def create_question(question: QuestionCreate):
    db = questions
    question_id = max(q["id"] for q in questions) + 1
    new_question = {"id": question_id, "topic": question.topic, "text": question.text}
    questions.append(new_question)
    return new_question


@app.get("/topics")  # - создание ручки
def get_topics():  # - метод
    #          сет чтобы не было дубликатов
    #           |  лист потому что нужно вернуть в привычный тип данных для фастапи, важ формат цо принять ца йо дер
    #           |    |  по ключу topics берет только определенные языки программирования
    #           |    |  |          ну а это просто генератор списков проходится по нашей базе данных
    #           |    |  |             |
    return set(list(q["topics"] for q in questions))




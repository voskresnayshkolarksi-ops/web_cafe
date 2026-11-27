from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse

app = FastAPI()

PRICES = {
    "cappuccino": 180,
    "cocoa": 150
}

@app.get("/", response_class=HTMLResponse)
def get_form():
    return """
    <!DOCTYPE html>
    <html lang="ru">
    <head><meta charset="UTF-8"><title>Калькулятор заказа</title></head>
    <body>
        <h1>Калькулятор кофейни «Перемена»</h1>
        <form action="/calculate" method="post">
            <label>Напиток:
                <select name="drink">
                    <option value="cappuccino">Капучино (180 ₽)</option>
                    <option value="cocoa">Какао (150 ₽)</option>
                </select>
            </label><br><br>
            <label>Количество чашек:
                <input type="number" name="quantity" value="2" min="1">
            </label><br><br>
            <label>
                <input type="checkbox" name="oat_milk" value="true"> Овсяное молоко (+30 ₽ за чашку)
            </label><br><br>
            <button type="submit">Рассчитать</button>
        </form>
    </body>
    </html>
    """

@app.post("/calculate", response_class=HTMLResponse)
def calculate(drink: str = Form(...), quantity: int = Form(...), oat_milk: bool = Form(False)):
    base_price = PRICES.get(drink, 0)
    milk_addon = 30 if oat_milk else 0
    total = (base_price + milk_addon) * quantity
    return f"""
    <!DOCTYPE html>
    <html lang="ru">
    <head><meta charset="UTF-8"><title>Итог</title></head>
    <body>
        <h2>Итоговая стоимость: {total} ₽</h2>
        <a href="/">← Посчитать ещё раз</a>
    </body>
    </html>
    """

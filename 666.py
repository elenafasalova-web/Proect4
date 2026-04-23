import tkinter as tk
from tkinter import ttk, messagebox
import requests
import json

API_KEY = 'ваш_api_ключ'  # вставьте ваш API-ключ

# создадим главное окно
root = tk.Tk()
root.title("Currency Converter")

# Валюты для выбора
currencies = ['USD', 'EUR', 'RUB', 'GBP', 'JPY']  # можно расширить

# Выбор валют (из и в)
from_currency = ttk.Combobox(root, values=currencies)
to_currency = ttk.Combobox(root, values=currencies)
from_currency.set('USD')
to_currency.set('EUR')

# Поле суммы
amount_entry = tk.Entry(root)

# Таблица истории
columns = ('from', 'to', 'amount', 'result')
history_table = ttk.Treeview(root, columns=columns, show='headings')
for col in columns:
    history_table.heading(col, text=col.capitalize())

# Кнопка конвертации
def convert():
    try:
        amount = float(amount_entry.get())
        if amount <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Ошибка", "Введите положительное число суммы")
        return
    
    from_curr = from_currency.get()
    to_curr = to_currency.get()
    if from_curr == '' or to_curr == '':
        messagebox.showerror("Ошибка", "Выберите валюту")
        return

    # Получение курса
    url = f'https://v6.exchangerate-api.com/v6/{API_KEY}/pair/{from_curr}/{to_curr}'
    response = requests.get(url).json()
    if response['result'] != 'success':
        messagebox.showerror("Ошибка", "Не удалось получить курс. Попробуйте позже.")
        return
    rate = response['conversion_rate']

    result = amount * rate

    # Обновление истории
    entry = {
        'from': from_curr,
        'to': to_curr,
        'amount': amount,
        'result': result
    }
    # Загружаем предыдущую историю
    try:
        with open('history.json', 'r') as f:
            history = json.load(f)
    except:
        history = []

    history.append(entry)
    with open('history.json', 'w') as f:
        json.dump(history, f)

    # Обновление таблицы
    history_table.insert('', 'end', values=(from_curr, to_curr, amount, result))

convert_button = tk.Button(root, text='Конвертировать', command=convert)

# Загрузка истории при запуске
try:
    with open('history.json', 'r') as f:
        history = json.load(f)
        for item in history:
            history_table.insert('', 'end', values=(item['from'], item['to'], item['amount'], item['result']))
except:
    pass

# Расположение элементов в интерфейсе
from_currency.grid(row=0, column=0, padx=5, pady=5)
to_currency.grid(row=0, column=1, padx=5, pady=5)
amount_entry.grid(row=0, column=2, padx=5, pady=5)
convert_button.grid(row=0, column=3, padx=5, pady=5)
history_table.grid(row=1, column=0, columnspan=4, padx=5, pady=5)

root.mainloop()

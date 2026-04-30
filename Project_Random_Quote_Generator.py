import tkinter as tk
from tkinter import ttk, messagebox
import json
import random

class QuoteGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Quote Generator")
        
        # Предопределенные цитаты
        self.quotes = [
            {"text": "Будь лучше сегодня, чем вчера.", "author": "Автор1", "topic": "мотивация"},
            {"text": "Обучение — ключ к успеху.", "author": "Автор2", "topic": "образование"},
            {"text": "Живи и радуйся каждому дню.", "author": "Автор3", "topic": "жизнь"},
            {"text": "Трудности делают нас сильнее.", "author": "Автор2", "topic": "мотивация"},
            {"text": "Знания — сила.", "author": "Автор4", "topic": "образование"}
        ]
        self.history = []

        self.create_widgets()
        self.load_history()

    def create_widgets(self):
        # Кнопка для генерации цитаты
        ttk.Button(self.root, text="Сгенерировать цитату", command=self.generate_quote).pack(pady=5)

        # Отображение текущей цитаты
        self.quote_label = ttk.Label(self.root, text="", wraplength=400, font=("Arial", 12))
        self.quote_label.pack(pady=5)

        # Фильтры
        filter_frame = ttk.Frame(self.root)
        filter_frame.pack(pady=5)

        ttk.Label(filter_frame, text="Фильтр по автору:").grid(row=0, column=0)
        self.author_filter = ttk.Entry(filter_frame)
        self.author_filter.grid(row=0, column=1)

        ttk.Label(filter_frame, text="Фильтр по теме:").grid(row=1, column=0)
        self.topic_filter = ttk.Entry(filter_frame)
        self.topic_filter.grid(row=1, column=1)

        ttk.Button(filter_frame, text="Применить фильтр", command=self.apply_filter).grid(row=2, column=0, pady=5)
        ttk.Button(filter_frame, text="Сбросить фильтр", command=self.load_history).grid(row=2, column=1, pady=5)

        # История
        ttk.Label(self.root, text="История:").pack()
        self.history_listbox = tk.Listbox(self.root, width=60)
        self.history_listbox.pack(pady=5)

    def generate_quote(self):
        quote = random.choice(self.quotes)
        display_text = f"\"{quote['text']}\" — {quote['author']} (тема: {quote['topic']})"
        self.quote_label.config(text=display_text)

        # Добавляем в историю
        self.history.append(quote)
        self.update_history_listbox()

    def update_history_listbox(self):
        self.history_listbox.delete(0, tk.END)
        for q in self.history:
            self.history_listbox.insert(tk.END, f"\"{q['text']}\" — {q['author']} (тема: {q['topic']})")
        self.save_history()

    def apply_filter(self):
        author_filter = self.author_filter.get().strip().lower()
        topic_filter = self.topic_filter.get().strip().lower()

        filtered = [q for q in self.history
                    if (author_filter in q['author'].lower() if author_filter else True) and
                       (topic_filter in q['topic'].lower() if topic_filter else True)]
        self.history_listbox.delete(0, tk.END)
        for q in filtered:
            self.history_listbox.insert(tk.END, f"\"{q['text']}\" — {q['author']} (тема: {q['topic']})")

    def load_history(self):
        try:
            with open("history.json", "r", encoding="utf-8") as f:
                self.history = json.load(f)
            self.update_history_listbox()
        except FileNotFoundError:
            self.history = []

    def save_history(self):
        with open("history.json", "w", encoding="utf-8") as f:
            json.dump(self.history, f, ensure_ascii=False, indent=4)

if __name__ == "__main__":
    root = tk.Tk()
    app = QuoteGenerator(root)
    root.mainloop()

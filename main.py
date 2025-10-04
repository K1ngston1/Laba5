import tkinter as tk
from tkinter import ttk, messagebox

# === БАЗА ЗНАНЬ (фрейми) ===
class FrameObject:
    def __init__(self, name, attributes=None, subframes=None):
        self.name = name
        self.attributes = attributes or {}
        self.subframes = subframes or {}

Фундамент = FrameObject("Фундамент", {
    "Тип": "стрічковий",
    "Матеріал": "бетон",
    "Глибина (м)": "1.5",
    "Гідроізоляція": "так"
})

Стіни = FrameObject("Стіни", {
    "Матеріал": "цегла",
    "Товщина (см)": "40",
    "Теплоізоляція": "мінеральна вата",
    "Колір": "світло-бежевий"
})

Дах = FrameObject("Дах", {
    "Тип": "двосхилий",
    "Матеріал покриття": "металочерепиця",
    "Кут нахилу (°)": "35",
    "Має мансарду": "так"
})

Вікна = FrameObject("Вікна", {
    "Кількість": "12",
    "Матеріал рам": "пластик",
    "Тип склопакету": "двокамерний"
})

Двері = FrameObject("Двері", {
    "Вхідні": "металеві",
    "Внутрішні": "дерев’яні",
    "Кількість": "8"
})

Комунікації = FrameObject("Комунікації", {
    "Опалення": "газове",
    "Водопостачання": "центральне",
    "Каналізація": "центральна",
    "Електрика (генератор)": "ні"
})

# Головний фрейм
Конструкція_будинку = FrameObject("Конструкція будинку", {
    "Тип будинку": "житловий",
    "Матеріал основний": "цегла",
    "Кількість поверхів": "2",
    "Площа (м²)": "180",
    "Має підвал": "так"
}, {
    "Фундамент": Фундамент,
    "Стіни": Стіни,
    "Дах": Дах,
    "Вікна": Вікна,
    "Двері": Двері,
    "Комунікації": Комунікації
})

class FrameViewerApp:
    def __init__(self, root, main_frame):
        self.root = root
        self.main_frame = main_frame
        self.root.title("Фреймова модель: Конструкція будинку")
        self.root.geometry("700x500")

        style = ttk.Style()
        style.configure("Treeview", font=("Arial", 11))
        style.configure("TButton", font=("Arial", 11))
        style.configure("TLabel", font=("Arial", 12))

        self.tree = ttk.Treeview(root)
        self.tree.heading("#0", text="Фрейми та властивості", anchor="w")
        self.tree.pack(side="left", fill="both", expand=True, padx=5, pady=5)


        scrollbar = ttk.Scrollbar(root, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side="left", fill="y")

        button_frame = tk.Frame(root)
        button_frame.pack(side="right", fill="y", padx=10, pady=10)

        ttk.Button(button_frame, text="Показати всі фрейми", command=self.display_frames).pack(fill="x", pady=5)
        ttk.Button(button_frame, text="Запит 1: Тип фундаменту", command=self.query_foundation_type).pack(fill="x", pady=5)
        ttk.Button(button_frame, text="Запит 2: Матеріал стін", command=self.query_wall_material).pack(fill="x", pady=5)
        ttk.Button(button_frame, text="Запит 3: Наявність мансарди", command=self.query_attic).pack(fill="x", pady=5)
        ttk.Button(button_frame, text="Очистити", command=self.clear_tree).pack(fill="x", pady=5)

    # Показати фрейми
    def display_frames(self):
        self.clear_tree()
        self.insert_frame("", self.main_frame)

    def insert_frame(self, parent, frame_obj):
        node = self.tree.insert(parent, "end", text=frame_obj.name)
        for key, value in frame_obj.attributes.items():
            self.tree.insert(node, "end", text=f"{key}: {value}")
        for sub_name, sub_frame in frame_obj.subframes.items():
            self.insert_frame(node, sub_frame)

    def clear_tree(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

    def query_foundation_type(self):
        answer = self.main_frame.subframes["Фундамент"].attributes["Тип"]
        messagebox.showinfo("Запит", f"Тип фундаменту: {answer}")

    def query_wall_material(self):
        answer = self.main_frame.subframes["Стіни"].attributes["Матеріал"]
        messagebox.showinfo("Запит", f"Матеріал стін: {answer}")

    def query_attic(self):
        answer = self.main_frame.subframes["Дах"].attributes["Має мансарду"]
        if answer == "так":
            messagebox.showinfo("Запит", "Будинок має мансарду.")
        else:
            messagebox.showinfo("Запит", "Будинок не має мансарди.")


if __name__ == "__main__":
    root = tk.Tk()
    app = FrameViewerApp(root, Конструкція_будинку)
    root.mainloop()

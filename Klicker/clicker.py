import tkinter as tk
from tkinter import messagebox
import os
import winsound

class PopcatApp:
    def __init__(self, root):
        self.root = root
        root.title("Popcat Clicker")
        root.geometry("900x820")
        root.resizable(False, False)

        self.count = 0
        self.points_per_click = 1
        self.anim_after_id = None

        # Уровни апгрейда
        self.upgrades = [
            {
                "cost": 25,
                "points_per_click": 2,
                "closed_gif": "cat_closed_upgraded.gif",
                "open_gif": "cat_open_upgraded.gif",
                "sound": "pop_upgraded.wav",
                "open_delay": 120  # время открытия рта в мс
            },
            {
                "cost": 50,
                "points_per_click": 4,
                "closed_gif": "cat_closed_super.gif",
                "open_gif": "cat_open_super.gif",
                "sound": "pop_super.wav",
                "open_delay": 450  # рот открыт дольше
            }
        ]
        self.current_upgrade = -1  # индекс текущего апгрейда

        # GIF и звук для начального состояния
        self.closed_photo = tk.PhotoImage(file="cat_closed.gif")
        self.open_photo   = tk.PhotoImage(file="cat_open.gif")
        self.sound_file = "pop.wav"
        self.open_delay = 120  # начальное время открытия рта

        # Верхняя панель
        top_frame = tk.Frame(root)
        top_frame.pack(fill="x", pady=10, padx=10)

        self.counter_label = tk.Label(top_frame, text=f"Клики: {self.count}", font=("Helvetica", 24, "bold"))
        self.counter_label.pack(side="left")

        self.upgrade_btn = tk.Button(top_frame, text=f"Upgrade ({self.upgrades[0]['cost']})",
                                     font=("Helvetica", 12, "bold"), command=self.buy_upgrade)
        self.upgrade_btn.pack(side="right")

        # Кот
        self.cat_label = tk.Label(root, image=self.closed_photo)
        self.cat_label.pack(pady=(20, 0))
        self.cat_label.bind("<Button-1>", self.on_click)
        root.bind("<space>", lambda e: self.on_click(None))

    def on_click(self, event):
        self.count += self.points_per_click
        self.counter_label.config(text=f"Клики: {self.count}")
        self.play_sound()
        self.animate()

    def animate(self):
        if self.anim_after_id:
            try:
                self.root.after_cancel(self.anim_after_id)
            except Exception:
                pass

        self.cat_label.config(image=self.open_photo)
        self.anim_after_id = self.root.after(self.open_delay, self.close_mouth)

    def close_mouth(self):
        self.cat_label.config(image=self.closed_photo)
        self.anim_after_id = None

    def play_sound(self):
        if os.path.exists(self.sound_file):
            winsound.PlaySound(self.sound_file, winsound.SND_FILENAME | winsound.SND_ASYNC)

    def buy_upgrade(self):
        next_index = self.current_upgrade + 1
        if next_index >= len(self.upgrades):
            messagebox.showinfo("Max upgrade")
            return

        upgrade = self.upgrades[next_index]

        if self.count >= upgrade["cost"]:
            self.count -= upgrade["cost"]
            self.points_per_click = upgrade["points_per_click"]
            self.counter_label.config(text=f"Clicks: {self.count}")

            # Обновляем GIF и звук
            self.closed_photo = tk.PhotoImage(file=upgrade["closed_gif"])
            self.open_photo   = tk.PhotoImage(file=upgrade["open_gif"])
            self.sound_file = upgrade["sound"]
            self.open_delay = upgrade["open_delay"]
            self.cat_label.config(image=self.closed_photo)

            self.current_upgrade = next_index

            # Настройка кнопки для следующего апгрейда или блокировка
            if self.current_upgrade + 1 < len(self.upgrades):
                self.upgrade_btn.config(text=f"Upgrade ({self.upgrades[self.current_upgrade + 1]['cost']})")
            else:
                self.upgrade_btn.config(state="disabled", text="Max Upgraded!")
        else:
            messagebox.showinfo("Недостаточно кликов", f"Для upgrade вам нужно сделать {upgrade['cost']} кликов!")

if __name__ == "__main__":
    root = tk.Tk()
    app = PopcatApp(root)
    root.mainloop()

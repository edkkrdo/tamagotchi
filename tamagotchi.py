import tkinter as tk
import random
import time

class Tamagotchi:
    def __init__(self):
        self.vida = 100
        self.energia = 80
        self.fome = 20
        self.sede = 20
        self.humor = 100
        self.dormindo = False

    def comer(self):
        self.fome = max(0, self.fome - 25)
        self.energia = min(100, self.energia + 5)
        self.humor = min(100, self.humor + 5)

    def beber(self):
        self.sede = max(0, self.sede - 30)
        self.humor = min(100, self.humor + 5)

    def dormir(self):
        self.dormindo = True

    def atualizar_sono(self):
        if self.dormindo:
            self.energia = min(100, self.energia + 2)

            if self.energia >= 100:
                self.dormindo = False

    def passar_tempo(self):
        if not self.dormindo:
            self.fome = min(100, self.fome + 1)
            self.sede = min(100, self.sede + 1)
            self.energia = max(0, self.energia - 1)
            self.humor = max(0, self.humor - 0.5)

        if self.fome > 80 or self.sede > 80 or self.energia < 20:
            self.vida = max(0, self.vida - 1)


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Tamagotchi - Elias Edition")
        self.pet = Tamagotchi()

        self.canvas = tk.Canvas(root, width=300, height=300, bg="white")
        self.canvas.pack(pady=10)

        self.label_stats = tk.Label(root, font=("Arial", 12))
        self.label_stats.pack(pady=10)

        btn_frame = tk.Frame(root)
        btn_frame.pack()

        tk.Button(btn_frame, text="🍗 Comer", command=self.comer).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="🥤 Beber", command=self.beber).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="😴 Dormir", command=self.dormir).grid(row=0, column=2, padx=5)

        self.draw_pet()
        self.update_stats()
        self.loop_tempo()

    # ----------------------------------------------------
    # Cores e expressões do mascote
    # ----------------------------------------------------
    def get_estado_pet(self):
        fome = self.pet.fome > 80
        sede = self.pet.sede > 80
        sono = self.pet.energia < 20

        # 1. Estado crítico total (vermelho)
        if fome and sede and sono:
            return "red", "= ("

        # 2. Fome alta
        if fome:
            return "orange", "= ("

        # 3. Sede alta
        if sede:
            return "deepskyblue", "= ("

        # 4. Sono crítico (quase dormindo)
        if sono:
            return "purple", "- . -"

        # 5. Feliz (humor alto)
        if self.pet.humor > 70:
            return "green", "= )"

        # 6. Humor normal / triste
        if self.pet.humor > 40:
            return "yellow", "= ("

        # 7. Muito triste
        return "red", "= ("

    # ----------------------------------------------------
    def draw_pet(self):
        self.canvas.delete("all")

        # fundo escuro quando dorme
        if self.pet.dormindo:
            self.canvas.config(bg="black")
        else:
            self.canvas.config(bg="white")

        cor, expressao = self.get_estado_pet()

        # corpo
        self.canvas.create_oval(100, 80, 200, 180, fill=cor)

        if self.pet.dormindo:
            # expressão de dormir
            self.canvas.create_text(150, 130, text="-_-", font=("Arial", 26), fill="white")
            self.canvas.create_text(150, 40, text="Zzz", font=("Arial", 24), fill="white")
        else:
            # desenha expressão normal conforme estado
            self.canvas.create_text(150, 130, text=expressao, font=("Arial", 26), fill="black")

    # ----------------------------------------------------
    def update_stats(self):
        if self.pet.dormindo:
            texto = (
                f"Vida: {self.pet.vida}\n"
                f"Energia: {self.pet.energia} (recuperando...)\n"
                f"Fome: {self.pet.fome}\n"
                f"Sede: {self.pet.sede}\n"
                f"Humor: {round(self.pet.humor)}"
            )
        else:
            texto = (
                f"Vida: {self.pet.vida}\n"
                f"Energia: {self.pet.energia}\n"
                f"Fome: {self.pet.fome}\n"
                f"Sede: {self.pet.sede}\n"
                f"Humor: {round(self.pet.humor)}"
            )

        self.label_stats.config(text=texto)
        self.draw_pet()

    def comer(self):
        self.pet.comer()
        self.update_stats()

    def beber(self):
        self.pet.beber()
        self.update_stats()

    def dormir(self):
        self.pet.dormir()
        self.update_stats()

    def loop_tempo(self):
        self.pet.passar_tempo()
        self.pet.atualizar_sono()

        self.update_stats()

        if self.pet.vida > 0:
            self.root.after(1000, self.loop_tempo)
        else:
            self.canvas.delete("all")
            self.canvas.config(bg="white")
            self.canvas.create_text(150, 150, text="💀 Seu Tamagotchi morreu...", font=("Arial", 14), fill="red")


root = tk.Tk()
app = App(root)
root.mainloop()

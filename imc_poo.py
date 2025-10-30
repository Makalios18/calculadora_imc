import tkinter as tk
class Aplicacion:
    def __init__(self):
        self.v1 = tk.Tk()
        self.v1.title("Formulario IMC")
        self.v1.geometry("400x300")
        self.v1.configure(background="lightblue")
        self.v1.resizable(0, 0)

        self.lbl_titulo = tk.Label(self.v1, text="Formulario IMC", bg="lightblue", font=("Arial", 20))
        self.lbl_titulo.place(x=100, y=10)

        self.lbl_peso = tk.Label(self.v1, text="Peso(kg)", bg="lightblue", font=("Arial", 17))
        self.lbl_peso.place(x=50, y=70)
        self.ent_peso = tk.Entry(self.v1, font=("Arial", 12))
        self.ent_peso.place(x=150, y=70)

        self.lbl_altura = tk.Label(self.v1, text="Altura(m)", bg="lightblue", font=("Arial", 17))
        self.lbl_altura.place(x=50, y=110)
        self.ent_altura = tk.Entry(self.v1, font=("Arial", 12))
        self.ent_altura.place(x=150, y=110)

        self.lbl_resultado = tk.Label(self.v1, text="Resultado:", bg="lightblue", font=("Arial", 12))
        self.lbl_resultado.place(x=50, y=190)

        self.lbl_val_imc = tk.Label(self.v1, text="*******", bg="lightblue", font=("Arial", 12))
        self.lbl_val_imc.place(x=150, y=170)

        self.btn_calcular = tk.Button(self.v1,text="Resultado", font=("Arial", 12), bg="green", fg="white", command=self.calcular_imc)
        self.btn_calcular.place(x=150, y=210)

        self.v1.mainloop()

    def calcular_imc(self):
        try:
            peso=float(self.ent_peso.get())
            altura=float(self.ent_altura.get())
            imc=peso/(altura ** 2)
            self.lbl_resultado.config(text=f"IMC: {imc:.2f}")
            if imc<18.5:
                self.lbl_val_imc.config(text="Bajo Peso", fg="blue")
            elif 18.5 <= imc < 24.9:
                self.lbl_val_imc.config(text="Peso Normal", fg="black")
            elif 25 <= imc < 29.9:
                self.lbl_val_imc.config(text="Sobrepeso", fg="green")
            elif 30 <= imc < 34.9:
                self.lbl_val_imc.config(text="Obesidad Leve", fg="yellow")
            elif 35 <= imc < 39.9:
                self.lbl_val_imc.config(text="Obesidad Moderada", fg="orange")
            elif imc > 40:
                self.lbl_val_imc.config(text="Obesidad Grave", fg="red")
        
        except ValueError:
                self.lbl_resultado.config(text="Entrada Invalida")

aplicacion=Aplicacion()
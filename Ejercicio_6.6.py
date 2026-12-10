import math
import tkinter as tk
from tkinter import messagebox, ttk

class CalculosNumericos:
    """Operaciones numéricas que lanzan excepciones aritméticas."""

    @staticmethod
    def logaritmo_neperiano(valor):
        if valor <= 0:
            raise ArithmeticError(
                "El logaritmo neperiano solo está definido para valores positivos"
            )
        return math.log(valor)

    @staticmethod
    def raiz_cuadrada(valor):
        if valor <= 0:
            raise ArithmeticError(
                "La raíz cuadrada solo se calcula para valores positivos"
            )
        return math.sqrt(valor)
    
class VentanaCalculos:
    def __init__(self, raiz):
        raiz.title("Cálculos numéricos")
        raiz.resizable(False, False)

        marco = ttk.Frame(raiz, padding=20)
        marco.grid()

        ttk.Label(
            marco, text="Cálculos numéricos", font=("TkDefaultFont", 14, "bold")
        ).grid(row=0, column=0, columnspan=2, pady=(0, 15))

        ttk.Label(marco, text="Valor:").grid(row=1, column=0, sticky="e", padx=(0, 10))
        self.entrada = ttk.Entry(marco, width=25)
        self.entrada.grid(row=1, column=1, pady=5)
        self.entrada.focus()

        botones = ttk.Frame(marco)
        botones.grid(row=2, column=0, columnspan=2, pady=15)
        ttk.Button(
            botones,
            text="Logaritmo neperiano",
            command=lambda: self.calcular("ln", CalculosNumericos.logaritmo_neperiano),
        ).grid(row=0, column=0, padx=5)
        ttk.Button(
            botones,
            text="Raíz cuadrada",
            command=lambda: self.calcular("√", CalculosNumericos.raiz_cuadrada),
        ).grid(row=0, column=1, padx=5)
        ttk.Button(botones, text="Limpiar", command=self.limpiar).grid(
            row=0, column=2, padx=5
        )

        zona = ttk.LabelFrame(marco, text="Resultado", padding=10)
        zona.grid(row=3, column=0, columnspan=2, sticky="ew")
        self.resultado = ttk.Label(zona, text="", width=50)
        self.resultado.grid()

    def mostrar(self, mensaje, color):
        self.resultado.configure(text=mensaje, foreground=color)

    def limpiar(self):
        self.entrada.delete(0, tk.END)
        self.mostrar("", "black")
        self.entrada.focus()

    def calcular(self, simbolo, operacion):
        try:
            # Se acepta coma o punto como separador decimal
            valor = float(self.entrada.get().replace(",", "."))
            resultado = operacion(valor)
            self.mostrar(f"{simbolo}({valor:g}) = {resultado:.6f}", "green")
        except ValueError:
            self.error("Debe ingresar un número válido")
        except ArithmeticError as e:
            self.error(str(e))
        except Exception as e:
            self.error(f"Error inesperado: {e}")
        finally:
            self.entrada.focus()

    def error(self, mensaje):
        self.mostrar(f"Error: {mensaje}", "red")
        messagebox.showerror("Error", mensaje)

def main():
    raiz = tk.Tk()
    VentanaCalculos(raiz)
    raiz.mainloop()

if __name__ == "__main__":
    main()
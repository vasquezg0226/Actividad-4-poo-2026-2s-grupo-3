import tkinter as tk
from tkinter import messagebox, ttk

class Vendedor:
    """Representa a un vendedor con nombre, apellidos y edad válida."""

    def __init__(self, nombre, apellidos, edad):
        # Si la edad no es válida se lanza una excepción y el objeto no se crea.
        Vendedor.verificar_edad(edad)
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = edad

    @staticmethod
    def verificar_edad(edad):
        """Lanza ValueError si la edad no cumple los requisitos."""
        if edad < 0 or edad > 120:
            raise ValueError("La edad no puede ser negativa ni mayor a 120")
        if edad < 18:
            raise ValueError("El vendedor debe ser mayor de 18 años")

    def texto(self):
        """Devuelve los valores de los atributos como texto."""
        return (
            f"Nombre: {self.nombre}\n"
            f"Apellidos: {self.apellidos}\n"
            f"Edad: {self.edad}"
        )

    def imprimir(self):
        """Muestra por pantalla (consola) los valores de los atributos."""
        print(self.texto())

class VentanaVendedor:
    """Ventana con el formulario para ingresar los datos del vendedor."""

    CAMPOS = [
        ("nombre", "Nombre:"),
        ("apellidos", "Apellidos:"),
        ("edad", "Edad:"),
    ]

    def __init__(self, raiz):
        self.raiz = raiz
        raiz.title("Registro de vendedor")
        raiz.resizable(False, False)

        marco = ttk.Frame(raiz, padding=20)
        marco.grid()

        ttk.Label(
            marco, text="Registro de vendedor", font=("TkDefaultFont", 14, "bold")
        ).grid(row=0, column=0, columnspan=2, pady=(0, 15))

        # Formulario una etiqueta y un campo de texto por cada dato
        self.entradas = {}
        for fila, (clave, etiqueta) in enumerate(self.CAMPOS, start=1):
            ttk.Label(marco, text=etiqueta).grid(
                row=fila, column=0, sticky="e", padx=(0, 10), pady=5
            )
            entrada = ttk.Entry(marco, width=30)
            entrada.grid(row=fila, column=1, pady=5)
            self.entradas[clave] = entrada

        # Botones
        botones = ttk.Frame(marco)
        botones.grid(row=4, column=0, columnspan=2, pady=15)
        ttk.Button(
            botones, text="Crear vendedor", command=self.crear_vendedor
        ).grid(row=0, column=0, padx=5)
        ttk.Button(botones, text="Limpiar", command=self.limpiar).grid(
            row=0, column=1, padx=5
        )

        # Área donde se muestra el resultado o el error
        zona = ttk.LabelFrame(marco, text="Resultado", padding=10)
        zona.grid(row=5, column=0, columnspan=2, sticky="ew")
        self.resultado = ttk.Label(zona, text="", justify="left", width=40)
        self.resultado.grid()

        self.entradas["nombre"].focus()
        raiz.bind("<Return>", lambda evento: self.crear_vendedor())

    def mostrar(self, mensaje, color):
        self.resultado.configure(text=mensaje, foreground=color)

    def limpiar(self):
        for entrada in self.entradas.values():
            entrada.delete(0, tk.END)
        self.mostrar("", "black")
        self.entradas["nombre"].focus()

    def crear_vendedor(self):
        try:
            nombre = self.entradas["nombre"].get().strip()
            apellidos = self.entradas["apellidos"].get().strip()
            if not nombre or not apellidos:
                raise ValueError("Debe ingresar el nombre y los apellidos")

            try:
                edad = int(self.entradas["edad"].get())
            except ValueError:
                raise ValueError("La edad debe ser un número entero") from None

            # Aquí puede lanzarse la excepción del enunciado
            vendedor = Vendedor(nombre, apellidos, edad)
            self.mostrar("Vendedor creado correctamente:\n" + vendedor.texto(), "green")
            vendedor.imprimir()
        except ValueError as e:
            self.mostrar(f"Error: {e}", "red")
            messagebox.showerror("Datos no válidos", str(e))

def main():
    raiz = tk.Tk()
    VentanaVendedor(raiz)
    raiz.mainloop()

if __name__ == "__main__":
    main()
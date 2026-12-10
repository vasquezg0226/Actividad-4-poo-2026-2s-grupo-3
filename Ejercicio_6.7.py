import tkinter as tk
from tkinter import messagebox, ttk

class EquipoLlenoError(Exception):
    """Se lanza al añadir un programador a un equipo que ya está lleno."""

class Programador:
    def __init__(self, nombre, apellidos):
        self.nombre = nombre
        self.apellidos = apellidos

class EquipoMaratonProgramacion:
    MIN_TAMANO = 2
    MAX_TAMANO = 3
    MAX_LONGITUD = 20  # el texto debe tener menos de 20 caracteres

    def __init__(self, nombre, universidad, lenguaje, tamano):
        if not (self.MIN_TAMANO <= tamano <= self.MAX_TAMANO):
            raise ValueError(
                f"El equipo debe tener entre {self.MIN_TAMANO} y "
                f"{self.MAX_TAMANO} programadores"
            )
        self.nombre = nombre
        self.universidad = universidad
        self.lenguaje = lenguaje
        self.tamano = tamano
        self.programadores = []

    def esta_completo(self):
        """Indica si el equipo ya tiene todos sus programadores."""
        return len(self.programadores) == self.tamano

    def anadir_programador(self, nombre, apellidos):
        """Valida y añade un programador. Lanza excepción si el equipo está lleno."""
        if self.esta_completo():
            raise EquipoLlenoError(
                f"El equipo está lleno: ya tiene {self.tamano} programadores"
            )
        self.validar_programador(nombre, apellidos)
        self.programadores.append(Programador(nombre, apellidos))

    @staticmethod
    def validar_programador(nombre, apellidos):
        """Lanza ValueError si nombre o apellidos no son texto válido."""
        for campo, valor in (("Nombre", nombre), ("Apellidos", apellidos)):
            if not valor.strip():
                raise ValueError(f"{campo}: no puede estar vacío")
            if not all(c.isalpha() or c.isspace() for c in valor):
                raise ValueError(
                    f"{campo}: debe contener solo texto (sin números ni símbolos)"
                )
            if len(valor) >= EquipoMaratonProgramacion.MAX_LONGITUD:
                raise ValueError(
                    f"{campo}: debe tener menos de "
                    f"{EquipoMaratonProgramacion.MAX_LONGITUD} caracteres"
                )

class VentanaEquipo:
    def __init__(self, raiz):
        self.equipo = None
        raiz.title("Maratón de programación")
        raiz.resizable(False, False)

        marco = ttk.Frame(raiz, padding=20)
        marco.grid()
        ttk.Label(
            marco, text="Maratón de programación", font=("TkDefaultFont", 14, "bold")
        ).grid(row=0, column=0, pady=(0, 15))

        # --- Datos del equipo ---
        zona_equipo = ttk.LabelFrame(marco, text="Datos del equipo", padding=10)
        zona_equipo.grid(row=1, column=0, sticky="ew")
        self.campos_equipo = {}
        for fila, (clave, etiqueta) in enumerate(
            [
                ("nombre", "Nombre del equipo:"),
                ("universidad", "Universidad:"),
                ("lenguaje", "Lenguaje de programación:"),
            ]
        ):
            ttk.Label(zona_equipo, text=etiqueta).grid(
                row=fila, column=0, sticky="e", padx=(0, 10), pady=4
            )
            entrada = ttk.Entry(zona_equipo, width=30)
            entrada.grid(row=fila, column=1, pady=4, sticky="w")
            self.campos_equipo[clave] = entrada

        ttk.Label(zona_equipo, text="Tamaño del equipo (2-3):").grid(
            row=3, column=0, sticky="e", padx=(0, 10), pady=4
        )
        self.var_tamano = tk.StringVar(value="2")
        spin = ttk.Spinbox(
            zona_equipo, from_=2, to=3, width=5, textvariable=self.var_tamano
        )
        spin.grid(row=3, column=1, sticky="w", pady=4)
        boton_crear = ttk.Button(
            zona_equipo, text="Crear equipo", command=self.crear_equipo
        )
        boton_crear.grid(row=4, column=0, columnspan=2, pady=(10, 0))
        self.widgets_equipo = list(self.campos_equipo.values()) + [spin, boton_crear]

        # --- Programadores ---
        zona_prog = ttk.LabelFrame(marco, text="Programadores", padding=10)
        zona_prog.grid(row=2, column=0, sticky="ew", pady=(12, 0))
        self.campos_prog = {}
        for fila, (clave, etiqueta) in enumerate(
            [("nombre", "Nombre:"), ("apellidos", "Apellidos:")]
        ):
            ttk.Label(zona_prog, text=etiqueta).grid(
                row=fila, column=0, sticky="e", padx=(0, 10), pady=4
            )
            entrada = ttk.Entry(zona_prog, width=30)
            entrada.grid(row=fila, column=1, pady=4, sticky="w")
            self.campos_prog[clave] = entrada
        boton_anadir = ttk.Button(
            zona_prog, text="Añadir programador", command=self.anadir_programador
        )
        boton_anadir.grid(row=2, column=0, columnspan=2, pady=8)
        self.lista = tk.Listbox(zona_prog, height=3, width=45)
        self.lista.grid(row=3, column=0, columnspan=2)
        self.contador = ttk.Label(zona_prog, text="Cree primero el equipo")
        self.contador.grid(row=4, column=0, columnspan=2, pady=(6, 0))
        self.widgets_prog = list(self.campos_prog.values()) + [boton_anadir]

        # --- Mensajes y reinicio ---
        self.mensaje = ttk.Label(marco, text="", width=58, wraplength=420)
        self.mensaje.grid(row=3, column=0, pady=(12, 0))
        ttk.Button(marco, text="Nuevo equipo", command=self.nuevo_equipo).grid(
            row=4, column=0, pady=(8, 0)
        )

        self.cambiar_estado(self.widgets_prog, "disabled")

    @staticmethod
    def cambiar_estado(widgets, estado):
        for w in widgets:
            w.configure(state=estado)

    def mostrar(self, texto, color):
        self.mensaje.configure(text=texto, foreground=color)

    def error(self, texto):
        self.mostrar(f"Error: {texto}", "red")
        messagebox.showerror("Error", texto)

    def actualizar_contador(self):
        total = len(self.equipo.programadores)
        estado = "equipo completo" if self.equipo.esta_completo() else "equipo incompleto"
        self.contador.configure(
            text=f"Programadores: {total}/{self.equipo.tamano} ({estado})"
        )

    def crear_equipo(self):
        try:
            nombre = self.campos_equipo["nombre"].get().strip()
            universidad = self.campos_equipo["universidad"].get().strip()
            lenguaje = self.campos_equipo["lenguaje"].get().strip()
            if not (nombre and universidad and lenguaje):
                raise ValueError("Debe completar nombre, universidad y lenguaje")
            try:
                tamano = int(self.var_tamano.get())
            except ValueError:
                raise ValueError("El tamaño debe ser un número entero") from None

            self.equipo = EquipoMaratonProgramacion(nombre, universidad, lenguaje, tamano)
            self.cambiar_estado(self.widgets_equipo, "disabled")
            self.cambiar_estado(self.widgets_prog, "normal")
            self.actualizar_contador()
            self.mostrar(f"Equipo «{nombre}» creado. Añada sus programadores.", "green")
            self.campos_prog["nombre"].focus()
        except ValueError as e:
            self.error(str(e))

    def anadir_programador(self):
        nombre = self.campos_prog["nombre"].get().strip()
        apellidos = self.campos_prog["apellidos"].get().strip()
        try:
            self.equipo.anadir_programador(nombre, apellidos)
            self.lista.insert(tk.END, f"{nombre} {apellidos}")
            for entrada in self.campos_prog.values():
                entrada.delete(0, tk.END)
            self.campos_prog["nombre"].focus()
            self.mostrar("Programador añadido correctamente", "green")
        except EquipoLlenoError as e:
            self.error(str(e))
        except ValueError as e:
            self.error(str(e))
        finally:
            self.actualizar_contador()

    def nuevo_equipo(self):
        self.equipo = None
        self.cambiar_estado(self.widgets_equipo, "normal")
        for entrada in list(self.campos_equipo.values()) + list(self.campos_prog.values()):
            entrada.delete(0, tk.END)
        self.var_tamano.set("2")
        self.lista.delete(0, tk.END)
        self.cambiar_estado(self.widgets_prog, "disabled")
        self.contador.configure(text="Cree primero el equipo")
        self.mostrar("", "black")

def main():
    raiz = tk.Tk()
    VentanaEquipo(raiz)
    raiz.mainloop()

if __name__ == "__main__":
    main()
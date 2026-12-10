import io
import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

class LeerArchivo:
    @staticmethod
    def leer(ruta):
        """Devuelve la lista de líneas del archivo de texto."""
        for codificacion in ("utf-8", "latin-1"):  # latin-1 por si el archivo es ANSI
            try:
                return LeerArchivo._leer_con(ruta, codificacion)
            except UnicodeDecodeError:
                continue

    @staticmethod
    def _leer_con(ruta, codificacion):
        flujo = None
        try:
            flujo = open(ruta, "rb")  # flujo de bytes (FileInputStream)
            entrada = io.TextIOWrapper(flujo, encoding=codificacion)  # InputStreamReader
            lineas = []
            linea = entrada.readline()  # readLine() de BufferedReader
            while linea != "":  # readline devuelve "" al final del archivo
                lineas.append(linea.rstrip("\r\n"))
                linea = entrada.readline()
            return lineas
        finally:
            if flujo is not None:
                flujo.close()  # el flujo se cierra siempre

class VentanaLeerArchivo:
    def __init__(self, raiz):
        raiz.title("Lectura de archivos")

        marco = ttk.Frame(raiz, padding=20)
        marco.grid()

        ttk.Label(
            marco, text="Lectura de archivos", font=("TkDefaultFont", 14, "bold")
        ).grid(row=0, column=0, columnspan=3, pady=(0, 15))

        ttk.Label(marco, text="Archivo:").grid(row=1, column=0, sticky="e", padx=(0, 10))
        self.ruta = tk.StringVar(
            value=os.path.join(os.path.dirname(os.path.abspath(__file__)), "prueba.txt")
        )
        ttk.Entry(marco, textvariable=self.ruta, width=50).grid(row=1, column=1)
        ttk.Button(marco, text="Examinar...", command=self.examinar).grid(
            row=1, column=2, padx=(8, 0)
        )

        botones = ttk.Frame(marco)
        botones.grid(row=2, column=0, columnspan=3, pady=12)
        ttk.Button(botones, text="Leer archivo", command=self.leer).grid(row=0, column=0, padx=5)
        ttk.Button(botones, text="Limpiar", command=self.limpiar).grid(row=0, column=1, padx=5)

        zona = ttk.LabelFrame(marco, text="Contenido del archivo", padding=8)
        zona.grid(row=3, column=0, columnspan=3, sticky="ew")
        self.texto = tk.Text(zona, width=70, height=12, state="disabled", wrap="word")
        barra = ttk.Scrollbar(zona, command=self.texto.yview)
        self.texto.configure(yscrollcommand=barra.set)
        self.texto.grid(row=0, column=0)
        barra.grid(row=0, column=1, sticky="ns")

        self.mensaje = ttk.Label(marco, text="")
        self.mensaje.grid(row=4, column=0, columnspan=3, pady=(10, 0))

    def mostrar_texto(self, contenido):
        self.texto.configure(state="normal")
        self.texto.delete("1.0", tk.END)
        self.texto.insert("1.0", contenido)
        self.texto.configure(state="disabled")

    def mostrar(self, mensaje, color):
        self.mensaje.configure(text=mensaje, foreground=color)

    def error(self, mensaje):
        self.mostrar(f"Error: {mensaje}", "red")
        messagebox.showerror("Error", mensaje)

    def examinar(self):
        ruta = filedialog.askopenfilename(
            title="Seleccione un archivo de texto",
            filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")],
        )
        if ruta:
            self.ruta.set(ruta)

    def limpiar(self):
        self.mostrar_texto("")
        self.mostrar("", "black")

    def leer(self):
        ruta = self.ruta.get().strip()
        self.mostrar_texto("")
        try:
            if not ruta:
                raise FileNotFoundError
            lineas = LeerArchivo.leer(ruta)
            self.mostrar_texto("\n".join(lineas))
            self.mostrar(f"Archivo leído correctamente ({len(lineas)} líneas)", "green")
        except FileNotFoundError:
            self.error("No se encontró el archivo indicado")
        except OSError as e:
            self.error(f"No se pudo leer el archivo: {e.strerror}")

def main():
    raiz = tk.Tk()
    VentanaLeerArchivo(raiz)
    raiz.mainloop()

if __name__ == "__main__":
    main()
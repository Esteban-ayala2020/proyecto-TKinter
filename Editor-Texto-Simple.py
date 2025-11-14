import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter.scrolledtext import ScrolledText

class EditorTexto:
    def __init__(self, root):
        # Ventana principal
        self.root = root
        self.root.title("Editor de texto - Tkinter")
        self.root.geometry("800x600")

        # Área de texto con scroll, ajuste por palabras y posibilidad de deshacer/rehacer
        self.text_area = ScrolledText(self.root, wrap='word', undo=True, font=("Consolas", 12))
        self.text_area.pack(fill=tk.BOTH, expand=1)

        # Ruta del archivo en disco (None si es nuevo)
        self.file_path = None

        # Crear el menú superior
        self.crear_menu()

    def crear_menu(self):
        menu_bar = tk.Menu(self.root)
        self.root.config(menu=menu_bar)

        # Menú Archivo
        archivo_menu = tk.Menu(menu_bar, tearoff=0)
        archivo_menu.add_command(label="Nuevo", command=self.nuevo_archivo)
        archivo_menu.add_command(label="Abrir...", command=self.abrir_archivo)
        archivo_menu.add_command(label="Guardar", command=self.guardar_archivo)
        archivo_menu.add_command(label="Guardar como...", command=self.guardar_como)
        archivo_menu.add_separator()
        archivo_menu.add_command(label="Salir", command=self.root.quit)
        menu_bar.add_cascade(label="Archivo", menu=archivo_menu)

        # Menú Edición
        edicion_menu = tk.Menu(menu_bar, tearoff=0)
        edicion_menu.add_command(label="Deshacer", command=self.text_area.edit_undo)
        edicion_menu.add_command(label="Rehacer", command=self.text_area.edit_redo)
        edicion_menu.add_separator()
        # Usamos event_generate para emular Ctrl+C/Ctrl+X/Ctrl+V
        edicion_menu.add_command(label="Copiar", command=lambda: self.root.focus_get().event_generate('<<Copy>>'))
        edicion_menu.add_command(label="Cortar", command=lambda: self.root.focus_get().event_generate('<<Cut>>'))
        edicion_menu.add_command(label="Pegar", command=lambda: self.root.focus_get().event_generate('<<Paste>>'))
        menu_bar.add_cascade(label="Edición", menu=edicion_menu)

    def nuevo_archivo(self):
        # Si hay cambios, preguntar antes de limpiar
        if self.confirmar_guardado():
            self.text_area.delete(1.0, tk.END)  # borrar todo
            self.file_path = None
            self.root.title("Nuevo archivo - Editor de texto")

    def abrir_archivo(self):
        # Preguntamos si hay que salvar antes de abrir otro archivo
        if self.confirmar_guardado():
            ruta = filedialog.askopenfilename(defaultextension=".txt",
                                              filetypes=[("Todos los archivos", "*.*"),
                                                         ("Archivos de texto", "*.txt")])
            if ruta:
                with open(ruta, "r", encoding="utf-8") as f:
                    contenido = f.read()
                self.text_area.delete(1.0, tk.END)
                self.text_area.insert(tk.END, contenido)
                self.file_path = ruta
                self.root.title(f"{ruta} - Editor de texto")

    def guardar_archivo(self):
        if self.file_path:  # ya tiene ruta -> sobrescribir
            with open(self.file_path, "w", encoding="utf-8") as f:
                f.write(self.text_area.get(1.0, tk.END))
        else:
            self.guardar_como()  # pedir ruta al usuario

    def guardar_como(self):
        ruta = filedialog.asksaveasfilename(defaultextension=".txt",
                                            filetypes=[("Todos los archivos", "*.*"),
                                                       ("Archivos de texto", "*.txt")])
        if ruta:
            with open(ruta, "w", encoding="utf-8") as f:
                f.write(self.text_area.get(1.0, tk.END))
            self.file_path = ruta
            self.root.title(f"{ruta} - Editor de texto")

    def confirmar_guardado(self):
        """Si el texto fue modificado, preguntar si guardar; devuelve False si cancelar."""
        if self.text_area.edit_modified():
            respuesta = messagebox.askyesnocancel("Guardar cambios", "¿Deseas guardar los cambios?")
            if respuesta:  # Sí
                self.guardar_archivo()
            elif respuesta is None:  # Cancelar -> interrumpir la operación que llamó a esto
                return False
        return True

if __name__ == "__main__":
    root = tk.Tk()
    app = EditorTexto(root)
    root.mainloop()

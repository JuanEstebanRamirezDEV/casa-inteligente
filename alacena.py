import tkinter as tk
from tkinter import messagebox, ttk
from agente_inteligente.gestor_bd import GestorInventario

class AlacenaApp:
    def __init__(self):
        """
        Inicializa la aplicación de la alacena
        """
        self.gestor = GestorInventario()
        self.alacena = self.gestor.obtener_inventario_completo()
        
        # Convertir unidades al cargar el inventario
        self._convertir_unidades()

        # Diccionario para mantener un registro de ventanas abiertas
        self.ventanas_abiertas = {}
        
        # Colores y estilos
        self.COLOR_FONDO = "#f5f5f5"
        self.COLOR_PRIMARIO = "#2196f3"
        self.COLOR_SECUNDARIO = "#ffffff"
        self.COLOR_TEXTO = "#333333"
        self.COLOR_EXITO = "#4caf50"
        self.COLOR_PELIGRO = "#f44336"

        # Configuración de columnas
        self.COLUMNAS = {
            'nombre': {'texto': 'Alimento', 'ancho': 200, 'peso': 2},
            'cantidad': {'texto': 'Cantidad', 'ancho': 150, 'peso': 1},
            'acciones': {'texto': 'Acciones', 'ancho': 100, 'peso': 1}
        }

    def _convertir_unidades(self):
        """
        Convierte las unidades de kg a gramos o de litros a mililitros y trunca a 4 decimales
        """
        for alimento in self.alacena:
            alimento['cantidad'], alimento['unidad'] = self._convertir_unidad(
                alimento['cantidad'], 
                alimento['unidad']
            )

    def _convertir_unidad(self, cantidad, unidad):
        """
        Convierte la cantidad de kg a gramos o de litros a mililitros y trunca a 4 decimales.
        """
        if unidad.lower() == 'kg':
            nueva_cantidad = cantidad * 1000
            nueva_unidad = 'g'
        elif unidad.lower() == 'lts':
            nueva_cantidad = cantidad * 1000
            nueva_unidad = 'ml'
        else:
            nueva_cantidad = cantidad
            nueva_unidad = unidad
        
        return round(nueva_cantidad * 10000) / 10000, nueva_unidad

    def _centrar_ventana(self, ventana, ancho, alto):
        """
        Centra una ventana en la pantalla
        """
        ancho_pantalla = ventana.winfo_screenwidth()
        alto_pantalla = ventana.winfo_screenheight()
        x = (ancho_pantalla // 2) - (ancho // 2)
        y = (alto_pantalla // 2) - (alto // 2)
        ventana.geometry(f"{ancho}x{alto}+{x}+{y}")

    def abrir_ventana_principal(self):
        """
        Crea y muestra la ventana principal de la alacena
        """
        self.ventana = tk.Tk()
        self.ventana.title("Gestión de Alacena")
        self.ventana.configure(bg=self.COLOR_FONDO)

        # Frame principal con padding
        main_frame = ttk.Frame(self.ventana, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Estilo para los widgets
        style = ttk.Style()
        style.configure("Header.TLabel", font=("Helvetica", 20, "bold"), background=self.COLOR_FONDO)
        style.configure("Column.TLabel", font=("Helvetica", 12, "bold"), background=self.COLOR_PRIMARIO, foreground="white", padding=10)
        style.configure("Row.TLabel", font=("Helvetica", 11), background=self.COLOR_SECUNDARIO, padding=10)
        
        # Título
        header = ttk.Label(
            main_frame, 
            text="Mi Alacena",
            style="Header.TLabel",
            anchor="center"
        )
        header.pack(pady=(0, 20))

        # Frame para la tabla
        self.table_frame = ttk.Frame(main_frame)
        self.table_frame.pack(fill=tk.BOTH, expand=True)

        # Configurar columnas
        for i, (key, config) in enumerate(self.COLUMNAS.items()):
            self.table_frame.grid_columnconfigure(i, weight=config['peso'], minsize=config['ancho'])

        # Crear cabeceras
        for i, (key, config) in enumerate(self.COLUMNAS.items()):
            ttk.Label(
                self.table_frame,
                text=config['texto'],
                style="Column.TLabel",
                anchor="center"
            ).grid(row=0, column=i, sticky="ew", padx=1)

        # Frame para el contenido scrollable
        canvas = tk.Canvas(self.table_frame, bg=self.COLOR_FONDO)
        scrollbar = ttk.Scrollbar(self.table_frame, orient="vertical", command=canvas.yview)
        self.frame_scrollable = ttk.Frame(canvas)

        # Configurar scroll
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.grid(row=1, column=0, columnspan=len(self.COLUMNAS), sticky="nsew")
        scrollbar.grid(row=1, column=len(self.COLUMNAS), sticky="ns")
        
        canvas_frame = canvas.create_window((0, 0), window=self.frame_scrollable, anchor="nw")
        
        # Configurar grid del frame scrollable
        for i, (key, config) in enumerate(self.COLUMNAS.items()):
            self.frame_scrollable.grid_columnconfigure(i, weight=config['peso'], minsize=config['ancho'])

        def ajustar_scroll(event):
            canvas.configure(scrollregion=canvas.bbox("all"))
            canvas.itemconfig(canvas_frame, width=canvas.winfo_width())
        
        self.frame_scrollable.bind("<Configure>", ajustar_scroll)
        canvas.bind("<Configure>", lambda e: canvas.itemconfig(canvas_frame, width=e.width))

        # Permitir que la tabla se expanda
        self.table_frame.grid_rowconfigure(1, weight=1)

        # Actualizar lista de alimentos
        self.actualizar_lista()

        # Ajustar tamaño de ventana y centrar
        self.ventana.update_idletasks()
        ancho_ventana = sum(config['ancho'] for config in self.COLUMNAS.values()) + 100  # Extra para scroll y padding
        alto_ventana = 500
        self._centrar_ventana(self.ventana, ancho_ventana, alto_ventana)

        return self.ventana

    def actualizar_lista(self):
        """
        Actualiza la lista de alimentos en la ventana principal
        """
        self.alacena = self.gestor.obtener_inventario_completo()
        self._convertir_unidades()

        # Limpiar lista actual
        for widget in self.frame_scrollable.winfo_children():
            widget.destroy()

        # Crear filas de alimentos
        for i, alimento in enumerate(self.alacena):
            row_bg = self.COLOR_SECUNDARIO if i % 2 == 0 else "#f8f8f8"
            
            # Nombre del alimento
            ttk.Label(
                self.frame_scrollable,
                text=alimento["nombre"],
                background=row_bg,
                anchor="w",
                padding=(10, 5)
            ).grid(row=i, column=0, sticky="ew", padx=1, pady=1)
            
            # Cantidad y unidad
            ttk.Label(
                self.frame_scrollable,
                text=f"{alimento['cantidad']} {alimento['unidad']}",
                background=row_bg,
                anchor="center",
                padding=(10, 5)
            ).grid(row=i, column=1, sticky="ew", padx=1, pady=1)
            
            # Frame para botones
            btn_frame = ttk.Frame(self.frame_scrollable)
            btn_frame.grid(row=i, column=2, sticky="ew", padx=1, pady=1)
            btn_frame.configure(style="Row.TFrame")
            
            # Centrar el botón en su frame
            btn_frame.grid_columnconfigure(0, weight=1)
            
            ttk.Button(
                btn_frame,
                text="Editar",
                command=lambda a=alimento: self.abrir_editor(a),
                style="Accent.TButton"
            ).grid(row=0, column=0, padx=5, pady=2)

    def abrir_editor(self, alimento):
        """
        Abre una ventana para editar la cantidad de un alimento específico
        """
        if alimento["nombre"] in self.ventanas_abiertas:
            self.ventanas_abiertas[alimento["nombre"]].lift()
            return

        def actualizar_cantidad(accion):
            try:
                cambio = float(entry_cantidad.get())
                cambio = cambio / 1000
                
                try:
                    resultado = self.gestor.agregar_cantidad(alimento["nombre"], cambio) if accion == "Agregar" else \
                               self.gestor.restar_cantidad(alimento["nombre"], cambio)
                    
                    if resultado:
                        self.actualizar_lista()
                        alimento_actualizado = next((a for a in self.alacena if a["nombre"] == alimento["nombre"]), None)
                        if alimento_actualizado:
                            label_cantidad["text"] = f"{alimento_actualizado['cantidad']} {alimento_actualizado['unidad']}"
                    else:
                        messagebox.showerror("Error", f"No se pudo {accion.lower()} la cantidad")
                
                except Exception as e:
                    messagebox.showerror("Error", str(e))
            
            except ValueError:
                messagebox.showerror("Error", "Por favor ingresa un número válido")

        def cerrar_ventana():
            editor.destroy()
            del self.ventanas_abiertas[alimento["nombre"]]

        # Crear ventana de edición
        editor = tk.Toplevel(self.ventana)
        self.ventanas_abiertas[alimento["nombre"]] = editor
        editor.title(f"Editar {alimento['nombre']}")
        editor.configure(bg=self.COLOR_FONDO)

        # Frame principal con padding
        main_frame = ttk.Frame(editor, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Grid layout para el contenido
        main_frame.grid_columnconfigure(0, weight=1)

        # Contenido
        ttk.Label(
            main_frame,
            text=alimento["nombre"],
            font=("Helvetica", 16, "bold"),
            background=self.COLOR_FONDO
        ).grid(row=0, column=0, pady=(0, 10))

        label_cantidad = ttk.Label(
            main_frame,
            text=f"{alimento['cantidad']} {alimento['unidad']}",
            font=("Helvetica", 14),
            background=self.COLOR_FONDO
        )
        label_cantidad.grid(row=1, column=0, pady=10)

        # Frame para entrada
        entry_frame = ttk.Frame(main_frame)
        entry_frame.grid(row=2, column=0, sticky="ew", pady=10)
        entry_frame.grid_columnconfigure(0, weight=1)
        
        entry_cantidad = ttk.Entry(entry_frame, font=("Helvetica", 12))
        entry_cantidad.grid(row=0, column=0, sticky="ew")

        # Frame para botones
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=3, column=0, sticky="ew", pady=10)

        ttk.Button(
            button_frame,
            text="Agregar",
            style="Success.TButton",
            command=lambda: actualizar_cantidad("Agregar")
        ).pack(side=tk.LEFT, padx=5)

        ttk.Button(
            button_frame,
            text="Descontar",
            style="Danger.TButton",
            command=lambda: actualizar_cantidad("Descontar")
        ).pack(side=tk.LEFT, padx=5)

        ttk.Button(
            button_frame,
            text="Cerrar",
            command=cerrar_ventana
        ).pack(side=tk.RIGHT, padx=5)

        # Centrar ventana
        editor.update_idletasks()
        self._centrar_ventana(editor, 400, 300)
        editor.protocol("WM_DELETE_WINDOW", cerrar_ventana)

    def ejecutar(self):
        """
        Inicia la aplicación de la alacena
        """
        self.abrir_ventana_principal()
        self.ventana.mainloop()

if __name__ == "__main__":
    app = AlacenaApp()
    app.ejecutar()
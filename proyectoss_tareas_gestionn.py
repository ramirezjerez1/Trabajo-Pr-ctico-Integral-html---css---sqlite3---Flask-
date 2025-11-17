from tkinter import *
from tkinter import messagebox
import sqlite3
from tkinter import ttk

ventana = Tk()
ventana.title("Gestión de Proyectos y Tareas")
ventana.geometry("1000x500")
ventana.config(bd=10, relief="ridge", bg="white")


conexion = sqlite3.connect("proyectos_tareas.db")
cursor = conexion.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS proyectos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombrepy TEXT NOT NULL,
    fechainicio TEXT,
    fechafin TEXT,
    descripcion TEXT
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS tareas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    proyecto_id INTEGER,
    nombre TEXT NOT NULL,
    fechacreacion TEXT,
    fechalimite TEXT,
    estado TEXT,
    descripcion TEXT,
    imagen TEXT,
    FOREIGN KEY (proyecto_id) REFERENCES proyectos(id)
)
''')

conexion.commit()

nombrepy = StringVar()
fechainicio = StringVar()
fechafin = StringVar()
descripcion_proyecto = StringVar()

nombre_tarea = StringVar()
fechacreacion = StringVar()
fechalimite = StringVar()
estado = StringVar()
descripcion_tarea = StringVar()
proyecto_id = StringVar()


def limpiar_campos_proyecto():
    nombrepy.set("")
    fechainicio.set("")
    fechafin.set("")
    descripcion_proyecto.set("")

def limpiar_campos_tarea():
    nombre_tarea.set("")
    fechacreacion.set("")
    fechalimite.set("")
    estado.set("")
    descripcion_tarea.set("")
    proyecto_id.set("")

def guardar_proyecto():
    try:
        conexion = sqlite3.connect("proyectos_tareas.db")
        cursor = conexion.cursor()
        
        cursor.execute("INSERT INTO proyectos (nombrepy, fechainicio, fechafin, descripcion) VALUES (?, ?, ?, ?)",
                      (nombrepy.get(), fechainicio.get(), fechafin.get(), descripcion_proyecto.get()))
        
        conexion.commit()
        conexion.close()
        
        messagebox.showinfo("Éxito", "Proyecto guardado correctamente")
        limpiar_campos_proyecto()
    except Exception as e:
        messagebox.showerror("Error", f"Error al guardar proyecto: {str(e)}")

def guardar_tarea():
    try:
        if not proyecto_id.get().isdigit():
            messagebox.showerror("Error", "El ID de proyecto debe ser un número válido.")
            return

        conexion = sqlite3.connect("proyectos_tareas.db")
        cursor = conexion.cursor()

        cursor.execute(
            "INSERT INTO tareas (proyecto_id, nombre, fechacreacion, fechalimite, estado, descripcion) VALUES (?, ?, ?, ?, ?, ?)",
            (int(proyecto_id.get()), nombre_tarea.get(), fechacreacion.get(), 
             fechalimite.get(), estado.get(), descripcion_tarea.get())
        )

        conexion.commit()
        conexion.close()

        messagebox.showinfo("Éxito", "Tarea guardada correctamente")
        limpiar_campos_tarea()

    except Exception as e:
        messagebox.showerror("Error", f"Error al guardar tarea: {str(e)}")

def mostrar_inner_join():
    try:
        conexion = sqlite3.connect("proyectos_tareas.db")
        cursor = conexion.cursor()
        
        cursor.execute('''
            SELECT p.id, p.nombrepy, p.fechainicio, p.fechafin, p.descripcion,
                   t.id, t.proyecto_id, t.nombre, t.fechacreacion, t.fechalimite, t.estado, t.descripcion
            FROM proyectos p
            INNER JOIN tareas t ON p.id = t.proyecto_id
        ''')
        
        registros = cursor.fetchall()
        conexion.close()
        
        ventana_join = Toplevel(ventana)
        ventana_join.title("Relación Proyectos - Tareas (INNER JOIN)")
        ventana_join.geometry("1200x400")
        ventana_join.config(bg="white")
        
        frame_tree = Frame(ventana_join)
        frame_tree.pack(fill=BOTH, expand=True, padx=10, pady=10)
        
        tree = ttk.Treeview(frame_tree, columns=("ID Proyecto", "Proyecto", "Inicio", "Fin", "Desc. Proyecto", 
                                                "ID Tarea", "ID Proyecto (Tarea)", "Tarea", "Creación", "Límite", "Estado", "Desc. Tarea"), show="headings")
        
        tree.heading("ID Proyecto", text="ID Proyecto")
        tree.heading("Proyecto", text="Proyecto")
        tree.heading("Inicio", text="Inicio")
        tree.heading("Fin", text="Fin")
        tree.heading("Desc. Proyecto", text="Desc. Proyecto")
        tree.heading("ID Tarea", text="ID Tarea")
        tree.heading("ID Proyecto (Tarea)", text="ID Proyecto (Tarea)")
        tree.heading("Tarea", text="Tarea")
        tree.heading("Creación", text="Creación")
        tree.heading("Límite", text="Límite")
        tree.heading("Estado", text="Estado")
        tree.heading("Desc. Tarea", text="Desc. Tarea")
        
        tree.column("ID Proyecto", width=80)
        tree.column("Proyecto", width=100)
        tree.column("Inicio", width=80)
        tree.column("Fin", width=80)
        tree.column("Desc. Proyecto", width=120)
        tree.column("ID Tarea", width=80)
        tree.column("ID Proyecto (Tarea)", width=120)
        tree.column("Tarea", width=100)
        tree.column("Creación", width=80)
        tree.column("Límite", width=80)
        tree.column("Estado", width=80)
        tree.column("Desc. Tarea", width=120)
        
        scrollbar = ttk.Scrollbar(frame_tree, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        
        for registro in registros:
            tree.insert("", "end", values=registro)
        
        tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        if not registros:
            Label(ventana_join, text="No hay relaciones entre proyectos y tareas", font=("Arial", 12), bg="white", fg="black").pack(pady=20)
        
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo realizar la consulta: {str(e)}")


marco_principal = Frame(ventana, bg="white")
marco_principal.pack(fill=BOTH, expand=True, padx=10, pady=10)

marco_superior = Frame(marco_principal, bg="white")
marco_superior.pack(side=TOP, fill=X, pady=10)

marco_proyectos = Frame(marco_superior, width=450, height=320)
marco_proyectos.config(
    padx=15,
    pady=15,
    bd=5,
    relief=SOLID,
    bg="white"
)
marco_proyectos.pack(side=LEFT, padx=10)
marco_proyectos.pack_propagate(False)

Label(marco_proyectos, text="Gestión de Proyectos", font=("Arial", 14, "bold"), bg="white", fg="black").pack(pady=10)

frame_campos_proyecto = Frame(marco_proyectos, bg="white")
frame_campos_proyecto.pack(fill=BOTH, expand=True)

Label(frame_campos_proyecto, text="Nombre del proyecto:", bg="white", fg="black").grid(row=0, column=0, sticky=W, pady=5)
Entry(frame_campos_proyecto, textvariable=nombrepy, width=30).grid(row=0, column=1, pady=5, padx=5)

Label(frame_campos_proyecto, text="Fecha de inicio:", bg="white", fg="black").grid(row=1, column=0, sticky=W, pady=5)
Entry(frame_campos_proyecto, textvariable=fechainicio, width=30).grid(row=1, column=1, pady=5, padx=5)

Label(frame_campos_proyecto, text="Fecha de fin:", bg="white", fg="black").grid(row=2, column=0, sticky=W, pady=5)
Entry(frame_campos_proyecto, textvariable=fechafin, width=30).grid(row=2, column=1, pady=5, padx=5)

Label(frame_campos_proyecto, text="Descripción:", bg="white", fg="black").grid(row=3, column=0, sticky=W, pady=5)
Entry(frame_campos_proyecto, textvariable=descripcion_proyecto, width=30).grid(row=3, column=1, pady=5, padx=5)

frame_botones_proyecto = Frame(marco_proyectos, bg="white")
frame_botones_proyecto.pack(pady=10)

Button(frame_botones_proyecto, text="Guardar Proyecto", command=guardar_proyecto, bg="white", fg="black", width=15).pack()

marco_tareas = Frame(marco_superior, width=450, height=320)
marco_tareas.config(
    padx=15,
    pady=15,
    bd=5,
    relief=SOLID,
    bg="white"
)
marco_tareas.pack(side=RIGHT, padx=10)
marco_tareas.pack_propagate(False)

Label(marco_tareas, text="Gestión de Tareas", font=("Arial", 14, "bold"), bg="white", fg="black").pack(pady=10)

frame_campos_tarea = Frame(marco_tareas, bg="white")
frame_campos_tarea.pack(fill=BOTH, expand=True)

Label(frame_campos_tarea, text="ID del proyecto:", bg="white", fg="black").grid(row=0, column=0, sticky=W, pady=5)
Entry(frame_campos_tarea, textvariable=proyecto_id, width=30).grid(row=0, column=1, pady=5, padx=5)

Label(frame_campos_tarea, text="Nombre de la tarea:", bg="white", fg="black").grid(row=1, column=0, sticky=W, pady=5)
Entry(frame_campos_tarea, textvariable=nombre_tarea, width=30).grid(row=1, column=1, pady=5, padx=5)

Label(frame_campos_tarea, text="Fecha creación:", bg="white", fg="black").grid(row=2, column=0, sticky=W, pady=5)
Entry(frame_campos_tarea, textvariable=fechacreacion, width=30).grid(row=2, column=1, pady=5, padx=5)

Label(frame_campos_tarea, text="Fecha límite:", bg="white", fg="black").grid(row=3, column=0, sticky=W, pady=5)
Entry(frame_campos_tarea, textvariable=fechalimite, width=30).grid(row=3, column=1, pady=5, padx=5)

Label(frame_campos_tarea, text="Estado:", bg="white", fg="black").grid(row=4, column=0, sticky=W, pady=5)
Entry(frame_campos_tarea, textvariable=estado, width=30).grid(row=4, column=1, pady=5, padx=5)

Label(frame_campos_tarea, text="Descripción:", bg="white", fg="black").grid(row=5, column=0, sticky=W, pady=5)
Entry(frame_campos_tarea, textvariable=descripcion_tarea, width=30).grid(row=5, column=1, pady=5, padx=5)

frame_botones_tarea = Frame(marco_tareas, bg="white")
frame_botones_tarea.pack(pady=10)

Button(frame_botones_tarea, text="Guardar Tarea", command=guardar_tarea, bg="white", fg="black", width=15).pack()

marco_boton_join = Frame(marco_principal, bg="white")
marco_boton_join.pack(side=TOP, pady=15)

Button(marco_boton_join, text="Ver Inner Join", command=mostrar_inner_join, bg="white", fg="black", 
       font=("Arial", 12, "bold"), width=15, height=2).pack()

limpiar_campos_proyecto()
limpiar_campos_tarea()

ventana.mainloop()
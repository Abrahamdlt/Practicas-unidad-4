'''Hacer un programa que en una base de datos...'''  # Descripción del programa / Program description

from tkinter import *  # Importa Tkinter / Imports Tkinter
from tkinter import messagebox  # Importa mensajes / Imports message boxes
from tkinter import ttk  # Importa widgets ttk / Imports ttk widgets
import sqlite3  # Base de datos SQLite / SQLite database
import tkinter as tk  # Importa tkinter como tk / Imports tkinter as tk

def crearBaseDatos():  # Crea la BD y tabla / Creates DB and table
    con = sqlite3.connect("calificaciones.db")  # Conexión BD / DB connection
    cursor = con.cursor()  # Cursor para ejecutar SQL / SQL cursor
    cursor.execute("""CREATE TABLE IF NOT EXISTS Calificaciones(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    alumno TEXT NOT NULL, calificacion INT NOT NULL)""")  # Crea tabla si no existe / Create table if not exist

    cursor.execute("SELECT * FROM calificaciones")  # Consulta registros / Query records
    if not cursor.fetchall():  # Si vacío / If empty
        cursor.execute("INSERT INTO calificaciones (alumno,calificacion) VALUES (?,?)",("Abraham","90"))  # Inserta dato demo / Insert sample data
        cursor.execute("INSERT INTO calificaciones (alumno,calificacion) VALUES (?,?)",("Carlos","70"))
        cursor.execute("INSERT INTO calificaciones (alumno,calificacion) VALUES (?,?)",("Oscar","100"))
    con.commit()  # Guarda cambios / Save changes
    con.close()  # Cerrar BD / Close DB

class Principal():  # Clase principal / Main class
    def __init__(self, master):  # Constructor / Constructor
        self.ven = master  # Ventana principal / Main window
        self.menus = tk.Menu(self.ven)  # Menú superior / Top menu
        self.ven.config(menu=self.menus)  # Asigna menú / Assign menu
        self.inicio()  # Llama interfaz / Load interface
        ancho = 500  # Ancho ventana / Window width
        alto = 500  # Alto ventana / Window height
        self.ven.title("Practica independiente")  # Título ventana / Window title
        ventana_alto = self.ven.winfo_screenmmwidth()  # Ancho pantalla / Screen width
        ventana_ancho = self.ven.winfo_screenmmheight()  # Alto pantalla / Screen height
        x = (ventana_alto // 2) - (ancho // 2)  # Posición X centrada / Center X
        y = (ventana_ancho // 2) - (alto // 2)  # Posición Y centrada / Center Y
        self.ven.geometry(f"{ancho}x{alto}+{x+500}+{y+250}")  # Ubica ventana / Set window position
        self.archivo = tk.Menu(self.menus,tearoff = 0)  # Menú Archivo / File menu
        self.archivo.add_command(label="Agregar", command=self.agregar)  # Opción agregar / Add option
        self.archivo.add_command(label="Eliminar", command=self.eliminar)  # Opción eliminar / Delete option
        self.archivo.add_command(label="Salir", command = self.salir)  # Opción salir / Exit option
        self.menus.add_cascade(label="Archivo", menu = self.archivo)  # Añade menú / Attach menu
        self.tabla.bind("<<TreeviewSelect>>", self.seleccionFila)  # Evento selección / Row select event

    def inicio(self):  # Crea GUI / Create GUI
            self.alumno = Entry(self.ven)  # Campo alumno / Student entry
            self.alumno.place(x=20, y=30)  # Posición / Position
            Label(self.ven, text="Alumno").place(x=20,y=10)  # Etiqueta / Label
            self.calificacion = Entry(self.ven)  # Campo calificación / Grade entry
            self.calificacion.place(x=20, y=70)
            Label(self.ven, text="Calificacion").place(x=20,y=50)
            columnas = ("ID","Alumno","Calificacion")  # Encabezados tabla / Table headers
            self.tabla = ttk.Treeview(self.ven, columns=columnas, show="headings")  # Tabla / Table
            self.tabla.place(x=20, y=110, width=450, heigh=370)
            for col in columnas:  # Configura columnas / Setup columns
                self.tabla.heading(col,text=col)  # Título / Title
                self.tabla.column(col, anchor="center", width=30)  # Alineación / Align
            scrolly = ttk.Scrollbar(self.ven,orient="vertical", command=self.tabla.yview)  # Scroll vertical / Vertical scroll
            scrolly.place(x=470, y=110, height=370, width=20)
            self.mostrartable()  # Muestra datos / Show data

    def salir(self):  # Cierra ventana / Close window
        self.ven.destroy()

    def seleccionFila(self, event):  # Selecciona fila / Select row
        try:
            index = self.tabla.selection()[0]  # Obtiene selección / Get selection
            valores = self.tabla.item(index,"values")  # Obtiene valores / Get values
            self.alumno.delete(0,END)  # Limpiar campo / Clear field
            self.calificacion.delete(0,END)
            self.alumno.insert(0,valores[1])  # Insertar alumno / Insert student
            self.calificacion.insert(0,valores[2])  # Insertar calificación / Insert grade
        except:
            messagebox.showerror("Error","Selecciona una fila")  # Error / Error

    def mostrartable(self):  # Mostrar BD en tabla / Show DB in table
        con = sqlite3.connect("calificaciones.db")  # Conexión / Connection
        cursor = con.cursor()
        cursor.execute("SELECT * FROM calificaciones")  # Obtener datos / Get data
        for i in cursor.fetchall():  # Insertar filas / Insert rows
            self.tabla.insert("",END,values=i)
        con.close()  # Cerrar BD / Close DB

    def agregar(self):  # Agregar registro / Add record
        if len(self.alumno.get()) != 0 and len(self.calificacion.get()) != 0:  # Validar / Validate
            con = sqlite3.connect("calificaciones.db")
            cursor = con.cursor()
            cursor.execute("INSERT INTO calificaciones (alumno,calificacion) VALUES (?,?)",(self.alumno.get(),self.calificacion.get()))  # Insertar / Insert
            con.commit()
            con.close()
            self.actualizarTabla()  # Refrescar / Refresh
        else:
            messagebox.showerror("Error","Faltan datos")  # Error / Error

    def eliminar(self):  # Eliminar registro / Delete record
        try:
            index = self.tabla.selection()[0]  # Selección / Selection
            valores = self.tabla.item(index,"values")  # Valores / Values
            id = valores[0]  # ID del registro / Record ID
            con = sqlite3.connect("calificaciones.db")
            cursor = con.cursor()
            cursor.execute("DELETE FROM calificaciones WHERE id=?",(id))  # Eliminar / Delete
            con.commit()
            con.close()
            self.actualizarTabla()  # Actualizar tabla / Refresh table
        except:
            messagebox.showerror("Error","Selecciona una fila")  # Error / Error

    def actualizarTabla(self):  # Limpiar y recargar / Clear and reload
        for i in self.tabla.get_children():  # Elimina filas / Delete rows
            self.tabla.delete(i)
        self.mostrartable()  # Cargar de nuevo / Reload

if __name__ == "__main__":  # Punto de entrada / Entry point
    crearBaseDatos()  # Crear BD / Create DB
    master = Tk()  # Ventana raíz / Root window
    app = Principal(master)  # Instancia GUI / GUI instance
    app.inicio()  # Crear interfaz / Build UI
    master.mainloop()  # Iniciar loop / Start loop

# Hacer un programa que guarde en una base de datos una clasificacion de animales,  # Explica propósito general / Explains general purpose
# si son perros voy a guardar nombre edad y raza, si son gatos solo puede guardar   # Describe campos para perros/gatos / Describes fields for dogs/cats
# nombre y edad, y si es ave, solo nombre edad y tipo de ave.                      # Describe campos para aves / Describes fields for birds

# PERROS: nombre edad y raza  # Lista requisitos para perros / Lists requirements for dogs
# GATOS: nombre y edad        # Lista requisitos para gatos / Lists requirements for cats
# AVES: nombre edad y tipo de ave  # Lista requisitos para aves / Lists requirements for birds

from tkinter import *       # Importa Tkinter completo / Imports full Tkinter
from tkinter import messagebox  # Importa mensajes emergentes / Imports pop-up messages
from tkinter import ttk      # Importa widgets avanzados / Imports advanced widgets
import sqlite3               # Importa SQLite / Imports SQLite
import tkinter as tk         # Alias para Tkinter / Tkinter alias

def crearBaseDatos():        # Función para crear DB / Function to create DB
    con = sqlite3.connect("animales.db")  # Conecta o crea DB / Connects or creates DB
    cursor = con.cursor()    # Crea cursor SQL / Creates SQL cursor
    cursor.execute("""CREATE TABLE IF NOT EXISTS animales(
                    animal TEXT NOT NULL,
                    nombre TEXT NOT NULL,
                    edad INT NOT NULL,
                    raza TEXT,
                    tipo_ave TEXT)""")   # Crea tabla si no existe / Creates table if exists
    con.commit()             # Guarda cambios / Saves changes
    con.close()              # Cierra conexión / Closes connection

class Principal():           # Clase principal GUI / Main GUI class
    def __init__(self, master):  # Constructor recibe ventana / Constructor receives window
        self.ven = master    # Guarda ventana / Stores window
        ancho = 500          # Ancho ventana / Window width
        alto = 500           # Alto ventana / Window height
        self.ven.title("Practica 2 Individual")  # Título / Title
        ventana_alto = self.ven.winfo_screenmmwidth()  # Obtiene ancho pantalla / Gets screen width
        ventana_ancho = self.ven.winfo_screenmmheight() # Obtiene alto pantalla / Gets screen height
        x = (ventana_alto // 2) - (ancho // 2)  # Calcula X centrado / Computes centered X
        y = (ventana_ancho // 2) - (alto // 2)  # Calcula Y centrado / Computes centered Y
        self.ven.geometry(f"{ancho}x{alto}+{x+500}+{y+250}") # Posiciona ventana / Positions window

    def inicio(self):         # Construcción interfaz / Builds interface
        
        # Cajas de texto
        self.nombre = Entry(self.ven)  # Entrada nombre / Name input
        self.nombre.place(x=100, y=50) # Posición / Position
        self.edad = Entry(self.ven)    # Entrada edad / Age input
        self.edad.place(x=100, y=100)
        self.raza = Entry(self.ven)    # Entrada raza / Breed input
        self.raza.place(x=250, y=50)
        self.tipo_ave = Entry(self.ven) # Entrada tipo ave / Bird type input
        self.tipo_ave.place(x=250, y=100)
        
        # Labels
        Label(self.ven, text=" Nombre ").place(x=105,y=30)  # Etiqueta nombre / Name label
        Label(self.ven, text=" Edad ").place(x=105,y=80)    # Etiqueta edad / Age label
        Label(self.ven, text=" Raza ").place(x=255,y=30)    # Etiqueta raza / Breed label
        Label(self.ven, text=" Tipo ").place(x=255,y=80)    # Etiqueta tipo ave / Bird type label
        Label(self.ven, text="Animal:", font=("TkDefaultFont", 10, "bold")).place(x=25, y=15) # Título / Title
        
        # RadioButton
        self.animal = StringVar(value='Perro')                  # Variable seleccion / Selected animal
        Radiobutton(self.ven,text='Perro',variable=self.animal, value='Perro', command=self.verificarAnimal).place(x=20, y=40)  
        Radiobutton(self.ven,text='Gato',variable=self.animal, value='Gato', command=self.verificarAnimal).place(x=20, y=70)
        Radiobutton(self.ven,text='Ave',variable=self.animal, value='Ave', command=self.verificarAnimal).place(x=20, y=100)
        
        # Botones
        self.agregarBtn = Button(self.ven, text="Agregar", command=self.agregar)  # Botón agregar / Add button
        self.agregarBtn.place(x=390, y=30, width=90)
        self.agregarBtn = Button(self.ven, text="Eliminar", command=self.eliminar) # Botón eliminar / Delete button
        self.agregarBtn.place(x=390, y=60, width=90)
        self.agregarBtn = Button(self.ven, text="Salir", command=self.salir)       # Botón salir / Exit button
        self.agregarBtn.place(x=390, y=90, width=90)
        
        # Ajustes finales
        self.verificarAnimal()      # Actualiza estado entradas / Updates input states
        
        # Tabla (Base de datos)
        columnas = ("Animal","Nombre","Edad","Raza","Tipo de Ave")  # Encabezados / Headers
        self.tabla = ttk.Treeview(self.ven, columns=columnas, show="headings")  # Tabla / Table
        self.tabla.place(x=20, y=140, width=450, heigh=370)
        for col in columnas:        # Configura columnas / Configures columns
            self.tabla.heading(col,text=col)
            self.tabla.column(col, anchor="center", width=30)
        scrolly = ttk.Scrollbar(self.ven,orient="vertical", command=self.tabla.yview) # Scroll / Scrollbar
        scrolly.place(x=470, y=140, height=370, width=20)
        self.mostrartable()         # Muestra BD / Shows DB records

    def eliminar(self):             # Función eliminar / Delete record
        seleccion = self.tabla.selection()  # Obtiene fila / Gets selected row
        if not seleccion:           # Si no selecciona / If none
            messagebox.showerror("Error", "No has seleccionado ninguna fila.")  
            return
        valores = self.tabla.item(seleccion, "values")  # Obtiene valores / Gets row values
        nombre = valores[1]         # Toma nombre / Uses name for deletion
        con = sqlite3.connect("animales.db")  # Conecta BD / Connects DB
        cursor = con.cursor()
        cursor.execute("DELETE FROM animales WHERE nombre = ?", (nombre,))  # Elimina por nombre / Deletes by name
        con.commit()
        con.close()
        self.tabla.delete(seleccion)  # Elimina de tabla / Removes from table
        messagebox.showinfo("Éxito", "Registro eliminado correctamente.")  # mensaje éxito / success message

    def actualizar(self):           # Refresca tabla / Refresh table
        for item in self.tabla.get_children():  # Borra filas / Clears rows
            self.tabla.delete(item)
        con = sqlite3.connect("animales.db")  
        cursor = con.cursor()
        cursor.execute("SELECT animal, nombre, edad, raza, tipo_ave FROM animales") # Consulta / Query
        registros = cursor.fetchall()  # Trae filas / Fetch rows
        con.close()
        for fila in registros:         # Inserta en tabla / Inserts into table
            self.tabla.insert("", "end", values=fila)

    def salir(self):                  # Cierra ventana / Closes window
        self.ven.destroy()

    def mostrartable(self):           # Muestra registros inicio / Load DB at start
        con = sqlite3.connect("animales.db")
        cursor = con.cursor()
        cursor.execute("SELECT * FROM animales")  # Selecciona todo / Select all
        for i in cursor.fetchall():   # Inserta filas / Inserts rows
            self.tabla.insert("",END,values=i)
        con.close()

    def verificarAnimal(self):         # Activa/desactiva campos / Enables/disables fields
        if self.animal.get() == 'Perro':
            self.limpiarEntry()
            self.nombre.config(state="normal")
            self.edad.config(state="normal")
            self.raza.config(state="normal")
            self.tipo_ave.config(state="disable")
        elif self.animal.get() == 'Gato':
            self.limpiarEntry()
            self.nombre.config(state="normal")
            self.edad.config(state="normal")
            self.raza.config(state="disable")
            self.tipo_ave.config(state="disable")
        elif self.animal.get() == 'Ave':
            self.limpiarEntry()
            self.nombre.config(state="normal")
            self.edad.config(state="normal")
            self.raza.config(state="disable")
            self.tipo_ave.config(state="normal")

    def insertarAnimal(self, animal, nombre, edad, raza, tipo_ave):  # Inserta DB / Inserts into DB
        con = sqlite3.connect("animales.db")
        cursor = con.cursor()
        cursor.execute("""
            INSERT INTO animales (animal, nombre, edad, raza, tipo_ave)
            VALUES (?, ?, ?, ?, ?)""", (animal, nombre, edad, raza, tipo_ave))  # Inserción / Insert
        con.commit()
        con.close()
        self.actualizar()  # Refresca tabla / Refresh table

    def agregar(self):     # Lógica agregar según tipo / Add logic per type
        if self.animal.get() == 'Perro':
            animall = self.animal.get()
            nombree = self.nombre.get()
            edadd = self.edad.get()
            razaa = self.raza.get()
            tipo_avee = "x"           # No aplica / Not used
            self.insertarAnimal(animall, nombree, edadd, razaa, tipo_avee)
            self.limpiarEntry()
        elif self.animal.get() == 'Gato':
            animall = self.animal.get()
            nombree = self.nombre.get()
            edadd = self.edad.get()
            razaa = "x"
            tipo_avee = "x"
            self.insertarAnimal(animall, nombree, edadd, razaa, tipo_avee)
            self.limpiarEntry()
        elif self.animal.get() == 'Ave':
            animall = self.animal.get()
            nombree = self.nombre.get()
            edadd = self.edad.get()
            razaa = "x"
            tipo_avee = self.tipo_ave.get()
            self.insertarAnimal(animall, nombree, edadd, razaa, tipo_avee)
            self.limpiarEntry()

    def limpiarEntry(self):       # Limpia entradas / Clears inputs
        self.nombre.delete(0,END)
        self.edad.delete(0,END)
        self.raza.delete(0,END)
        self.tipo_ave.delete(0,END)

if __name__ == "__main__":       # Punto de inicio / Entry point
    crearBaseDatos()             # Crea DB / Creates DB
    master = Tk()                # Crea ventana / Creates window
    app = Principal(master)      # Instancia app / App instance
    app.inicio()                 # Inicia GUI / Starts GUI
    master.mainloop()            # Loop principal / Main loop
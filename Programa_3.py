from tkinter import *                               # Importa todos los widgets de Tkinter / Imports all Tkinter widgets
from tkinter import messagebox                      # Importa cuadro de mensajes / Imports message boxes
from tkinter import ttk                             # Importa widgets avanzados / Imports advanced widgets
import sqlite3                                      # Importa SQLite / Imports SQLite
import tkinter as tk                                # Importa Tkinter con alias / Imports Tkinter as alias
import random                                       # Importa módulo random / Imports random module

def crearBaseDatos():
    con = sqlite3.connect("tienda.db")              # Conecta a la base de datos / Connects to database
    cursor = con.cursor()                           # Crea cursor / Creates cursor
    cursor.execute("""CREATE TABLE IF NOT EXISTS productos(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    codigo TEXT NOT NULL,
                    producto TEXT NOT NULL,
                    precio FLOAT NOT NULL)""")       # Crea tabla productos si no existe / Creates products table
    cursor.execute("""CREATE TABLE IF NOT EXISTS almacen(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    codigoProducto TEXT NOT NULL,
                    stock INTEGER NOT NULL,
                    descripcion TEXT NOT NULL)""")   # Crea tabla almacen si no existe / Creates storage table
    con.commit()                                    # Guarda cambios / Saves changes
    con.close()                                     # Cierra conexión / Closes connection

class Principal():
    def __init__(self, master):
        self.ven = master                           # Guarda ventana principal / Stores main window
        ancho = 700                                  # Ancho ventana / Window width
        alto = 340                                   # Alto ventana / Window height
        self.ven.title("Programa 2 - Parcial 3")     # Título ventana / Window title
        ventana_alto = self.ven.winfo_screenmmwidth()  # Obtiene ancho pantalla / Gets screen width
        ventana_ancho = self.ven.winfo_screenmmheight() # Obtiene alto pantalla / Gets screen height
        x = (ventana_alto // 2) - (ancho // 2)       # Calcula posición X / Calculates X position
        y = (ventana_ancho // 2) - (alto // 2)       # Calcula posición Y / Calculates Y position
        self.ven.geometry(f"{ancho}x{alto}+{x+500}+{y+250}")  # Centra ventana / Centers window
        self.index = -1                              # Índice sin selección / No selection index

    def inicio(self):
        self.us = Label(self.ven, text=f"CRUD de productos", font=("TkDefaultFont", 15, "bold"))
                                                      # Título de la app / App title
        self.us.place(x=450, y=20)                    # Posiciona título / Positions title
        Label(self.ven, text="Producto").place(y=10,x=10)  # Etiqueta producto / Product label
        self.producto = Entry(self.ven)               # Caja producto / Product entry
        self.producto.place(y=30,x=10)
        Label(self.ven, text="Descripcion").place(y=10,x=150) # Etiqueta descripción / Description label
        self.descripcion = Entry(self.ven)            # Entrada descripción / Description entry
        self.descripcion.place(y=30,x=150)
        Label(self.ven, text="Precio").place(y=10,x=290)    # Etiqueta precio / Price label
        self.precio = Entry(self.ven)                 # Entrada precio / Price entry
        self.precio.place(y=30,x=290,width=50)
        Label(self.ven, text="Cantidad").place(y=10,x=358) # Etiqueta cantidad / Stock label
        self.cantidad = Entry(self.ven)               # Entrada cantidad / Stock entry
        self.cantidad.place(y=30,x=360,width=50)

        columnas = ("ID","CODIGO","PRODUCTO","PRECIO","DESCRIPCION","STOCK")  # Define columnas / Defines columns
        self.tabla = ttk.Treeview(self.ven, columns=columnas, show="headings")
                                                      # Crea tabla / Creates table
        self.tabla.place(x=10, y=70, width=650, heigh=220)  # Posiciona tabla / Positions table
        for col in columnas:                          # Itera columnas / Loops columns
            self.tabla.heading(col,text=col)          # Asigna encabezado / Sets header
            self.tabla.column(col, anchor="center", width=30)  # Centra y fija ancho / Centers and sizes

        scrolly = ttk.Scrollbar(self.ven,orient="vertical", command=self.tabla.yview)
                                                      # Scroll vertical / Vertical scrollbar
        scrolly.place(x=660, y=70, height=220, width=20)

        self.agregar = Button(self.ven, text="Agregar", font=("TkDefaultFont", 10), command=self.agregarProducto)
                                                      # Botón agregar / Add button
        self.agregar.place(x=10, y=300, width=100)

        self.modificar = Button(self.ven, text="Modificar", font=("TkDefaultFont", 10), state="disabled", command= self.modificarProducto)
                                                      # Botón modificar / Edit button
        self.modificar.place(x=120, y=300, width=100)

        self.eliminar = Button(self.ven, text="Eliminar", font=("TkDefaultFont", 10), state="disabled",command=self.eliminarProducto)
                                                      # Botón eliminar / Delete button
        self.eliminar.place(x=230, y=300, width=100)

        self.tabla.bind("<<TreeviewSelect>>", self.seleccionFila)
                                                      # Detecta selección / Detects selection
        self.mostrarDatos()                           # Muestra datos al iniciar / Loads initial data

    def actualizarTabla(self):
        for i in self.tabla.get_children():           # Limpia tabla / Clears table
            self.tabla.delete(i)
        self.mostrarDatos()                           # Recarga datos / Reloads data
        self.limpiarCajas()                           # Limpia entradas / Clears inputs

    def mostrarDatos(self):
        con = sqlite3.connect("tienda.db")            # Conecta db / Connects db
        cursor = con.cursor()
        cursor.execute("""
            SELECT productos.id,
                productos.codigo,
                productos.producto,
                productos.precio,
                almacen.descripcion,
                almacen.stock
            FROM productos
            INNER JOIN almacen
            ON productos.codigo = almacen.codigoProducto
        """)                                           # Consulta datos unidos / Joined query
        for i in cursor.fetchall():                    # Itera resultados / Iterates results
            self.tabla.insert("",END,values=i)         # Inserta en tabla / Inserts into table
        con.commit()
        con.close()

    def agregarProducto(self):
        if not self.verificar():                       # Verifica si existe / Checks existence
            valores = self.tabla.item(self.index,"values")
            p = self.producto.get()
            d = self.descripcion.get()
            pre = self.precio.get()
            id = valores[0]
            des = self.descripcion.get()
            can = self.cantidad.get()
            codigo = p[:2].upper() + str(random.randint(0,100)) + d[0].upper()
                                                      # Genera código / Generates code
            con = sqlite3.connect("tienda.db")
            cursor = con.cursor()
            cursor.execute("UPDATE productos SET codigo=?, producto=?, precio=? WHERE id=?",(codigo,p,pre,id))
                                                      # Actualiza producto / Updates product
            cursor.execute("UPDATE almacen SET codigoProducto=?, stock=?, descripcion=? WHERE id=?",(codigo,can,des,id))
                                                      # Actualiza almacén / Updates stock
            con.commit()
            con.close()
            self.actualizarTabla()
        else:
            p = self.producto.get()
            d = self.descripcion.get()
            pr = self.precio.get()
            s = self.cantidad.get()
            if len(p) != 0 and len(d) != 0 and len(pr) != 0 and len(s) != 0:
                prf = float(pr)
                st = int(s)
                codigo = p[:2].upper() + str(random.randint(0,100)) + d[0].upper()
                                                      # Genera código / Generates code
                con = sqlite3.connect("tienda.db")
                cursor = con.cursor()
                cursor.execute("INSERT INTO productos (codigo,producto,precio) VALUES (?,?,?)",(codigo,p,prf))
                                                      # Inserta producto / Inserts product
                cursor.execute("INSERT INTO almacen (codigoProducto,descripcion,stock) VALUES (?,?,?)",(codigo,d,st))
                                                      # Inserta almacén / Inserts stock
                con.commit()
                con.close()
                self.actualizarTabla()

    def limpiarCajas(self):
        self.producto.delete(0,END)                    # Limpia producto / Clears product
        self.descripcion.delete(0,END)                 # Limpia descripción / Clears description
        self.precio.delete(0,END)                      # Limpia precio / Clears price
        self.cantidad.delete(0,END)                    # Limpia cantidad / Clears stock

    def seleccionFila(self,event):
        self.limpiarCajas()                            # Limpia antes de cargar / Clears before filling
        try:
            self.index = self.tabla.selection()[0]     # Obtiene selección / Gets selection
        except:
            return
        valores = self.tabla.item(self.index,"values") # Obtiene valores / Gets row data
        self.producto.insert(0,valores[2])             # Muestra producto / Shows product
        self.precio.insert(0,valores[3])               # Muestra precio / Shows price
        self.descripcion.insert(0,valores[4])          # Muestra descripción / Shows description
        self.cantidad.insert(0,valores[5])             # Muestra stock / Shows stock
        self.agregar.config(state="disabled")          # Desactiva agregar / Disables add
        self.modificar.config(state="normal")          # Activa modificar / Enables edit
        self.eliminar.config(state="normal")           # Activa eliminar / Enables delete

    def eliminarProducto(self):
        self.limpiarCajas()
        try:
            self.index = self.tabla.selection()[0]
        except:
            return
        valores = self.tabla.item(self.index,"values")
        id = valores[0]
        con = sqlite3.connect("tienda.db")
        cursor = con.cursor()
        cursor.execute("DELETE FROM productos WHERE id=?",(id))  # Borra producto / Deletes product
        cursor.execute("DELETE FROM almacen WHERE id=?",(id))    # Borra almacén / Deletes stock
        con.commit()
        con.close()
        self.actualizarTabla()
        self.agregar.config(state="normal")
        self.modificar.config(state="disabled")
        self.eliminar.config(state="disabled")

    def modificarProducto(self):
        self.limpiarCajas()
        try:
            self.index = self.tabla.selection()[0]
        except:
            return
        valores = self.tabla.item(self.index,"values")
        id = valores[0]
        pro = self.producto.get()
        pre = self.precio.get()
        des = self.descripcion.get()
        can = self.cantidad.get()
        if len(pro) != 0 and len(pre) != 0 and len(des) != 0 and len(can) != 0:
            p = self.producto.get()
            d = self.descripcion.get()
            codigo = p[:2].upper() + str(random.randint(0,100)) + d[0].upper()
                                                        # Nuevo código / New code
            con = sqlite3.connect("tienda.db")
            cursor = con.cursor()
            cursor.execute("UPDATE productos SET codigo=?, producto=?, precio=? WHERE id=?",(codigo,pro,pre,id))
                                                        # Actualiza producto / Updates product
            cursor.execute("UPDATE almacen SET codigoProducto=?, stock=?, descripcion=? WHERE id=?",(codigo,can,des,id))
                                                        # Actualiza almacén / Updates stock
            con.commit()
            con.close()
            self.actualizarTabla()
            self.agregar.config(state="normal")
            self.modificar.config(state="disabled")
            self.eliminar.config(state="disabled")
        else:
            messagebox.showerror("Error","Faltan datos") # Error datos faltantes / Missing data error

    def verificar(self):
        p = self.producto.get()
        d = self.descripcion.get()
        pr = self.precio.get()
        s = self.cantidad.get()
        if len(p) != 0 and len(d) != 0 and len(pr) != 0 and len(s) != 0:
            con = sqlite3.connect("tienda.db")
            cursor = con.cursor()
            cursor.execute("SELECT producto FROM productos WHERE producto=?",(p,))
                                                        # Busca producto / Searches product
            resultado = cursor.fetchone()
            con.commit()
            con.close()
            if not resultado:
                return True                             # No existe / Doesn't exist
            else:
                return False                            # Ya existe / Already exists

if __name__ == "__main__":
    crearBaseDatos()                                   # Crea DB / Creates DB
    master = Tk()                                      # Crea ventana / Creates window
    app = Principal(master)                            # Crea app / Creates app
    app.inicio()                                       # Inicia app / Starts app
    master.mainloop()                                  # Ejecuta loop / Runs loop

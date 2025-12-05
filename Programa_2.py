from tkinter import *  # Importa Tkinter base / Imports base Tkinter
from tkinter import messagebox  # Importa mensajes emergentes / Imports message boxes
from tkinter import ttk  # Importa widgets avanzados / Imports advanced widgets
import sqlite3  # Importa SQLite / Imports SQLite
import tkinter as tk  # Alias para Tkinter / Alias for Tkinter

def crearBaseDatos():  # Crea DB si no existe / Creates DB if not exists
    con = sqlite3.connect("usuarios.db")  # Conecta BD / Connects DB
    cursor = con.cursor()  # Cursor de BD / DB cursor
    cursor.execute("""CREATE TABLE IF NOT EXISTS usuarios(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    usuario TEXT NOT NULL, password TEXT NOT NULL)""")
    
    cursor.execute("SELECT * FROM usuarios WHERE usuario = 'admin'")  # Busca admin / Checks for admin
    if not cursor.fetchone():  # Si no existe / If not found
        cursor.execute("INSERT INTO usuarios (usuario,password) VALUES (?,?)",("admin","12345"))  # Inserta admin / Inserts admin
    con.commit()  # Guarda cambios / Save changes
    con.close()  # Cierra BD / Close DB

class Principal():  # Ventana login / Login window
    def __init__(self, master):  # Constructor / Constructor
        self.ven = master  # Guarda ventana / Stores window
        ancho = 250  # Ancho / Width
        alto = 200  # Alto / Height
        self.ven.title("Programa 2 - Parcial 3")  # Título / Title
        ventana_alto = self.ven.winfo_screenmmwidth()  # Ancho pantalla / Screen width
        ventana_ancho = self.ven.winfo_screenmmheight()  # Alto pantalla / Screen height
        x = (ventana_alto // 2) - (ancho // 2)  # Centro X / Center X
        y = (ventana_ancho // 2) - (alto // 2)  # Centro Y / Center Y
        self.ven.geometry(f"{ancho}x{alto}+{x+500}+{y+250}")  # Posición final / Final position

    def inicio(self):  # Elementos de login / Login widgets
        Label(self.ven, text="Usuario").place(x=55,y=20)  # Etiqueta usuario / Username label
        self.usuario = Entry(self.ven)  # Entrada usuario / Username entry
        self.usuario.place(x=50, y=50)  # Posición / Position
        Label(self.ven, text="Contraseña").place(x=55,y=70)  # Etiqueta pass / Password label
        self.password = Entry(self.ven, show="*")  # Entrada oculta / Hidden password entry
        self.password.place(x=50, y=100)  # Posición / Position
        Button(self.ven, text="Enviar", width=16, command=self.enviar).place(x=50,y=140)  # Botón login / Login button
        Button(self.ven, text="Salir", width=16, command=self.salir).place(x=50,y=170)  # Botón salir / Exit button

    def enviar(self):  # Validación login / Login validation
        u = self.usuario.get()  # Obtiene usuario / Gets username
        c = self.password.get()  # Obtiene pass / Gets password
        con = sqlite3.connect("usuarios.db")  # Conecta BD / Connects DB
        cursor = con.cursor()  # Cursor / Cursor
        cursor.execute("SELECT * FROM usuarios WHERE usuario=? and password=?", (u,c))  # Consulta / Query
        resultado = cursor.fetchone()  # Resultado / Result
        con.close()  # Cierra BD / Close DB
        if resultado:  # Si existe / If exists
            self.ven.withdraw()  # Oculta login / Hides login
            otra = Toplevel(self.ven)  # Nueva ventana / New window
            self.usuario.delete(0,END)  # Limpia campo / Clears field
            self.password.delete(0,END)  # Limpia campo / Clears field
            Ventana2(otra, self.ven, u)  # Abre ventana 2 / Opens window 2
        else:
            messagebox.showerror("ERROR", "Datos incorrectos.")  # Error / Error
            self.usuario.delete(0,END)  # Limpia / Clear
            self.password.delete(0,END)  # Limpia / Clear

    def salir(self):  # Cierra todo / Closes everything
        self.ven.destroy()

# ------------------------------- Ventana 2 ------------------------------- #

class Ventana2():  # Ventana principal / Main window
    def __init__(self, master, ven, u):  # Constructor / Constructor
        self.dos = master  # Guarda ventana / Stores window
        ancho = 450  # Ancho / Width
        alto = 300  # Alto / Height
        self.dos.title("Programa 1 - Parcial 3")  # Título / Title
        ventana_alto = self.dos.winfo_screenmmwidth()  # Ancho / Screen width
        ventana_ancho = self.dos.winfo_screenmmheight()  # Alto / Screen height
        x = (ventana_alto // 2) - (ancho // 2)  # Centro X / Center X
        y = (ventana_ancho // 2) - (alto // 2)  # Centro Y / Center Y
        self.dos.geometry(f"{ancho}x{alto}+{x+500}+{y+250}")  # Posición / Position
        self.ven = ven  # Ventana login / Login window
        self.usuariologin = u  # Usuario actual / Current user
        self.us = Label(self.dos, text="")  # Etiqueta bienvenida / Welcome label
        self.us.place(x=370,y=1)  # Posición / Position
        self.mostrar()  # Coloca campos / Places input fields
        self.mostrartable()  # Llena tabla / Fills table
        self.menus = tk.Menu(self.dos)  # Crea menú / Creates menu
        self.dos.config(menu=self.menus)  # Asigna menú / Sets menu
        self.archivo = tk.Menu(self.menus,tearoff = 0)  # Submenú / Submenu
        self.archivo.add_command(label="Agregar", command = self.crearUsuario)  # Opción agregar / Add option
        self.indexAgregar = self.archivo.index("end")  # Guarda índice / Saves index
        self.archivo.add_command(label="Modificar", command = self.modificarUsuario)  # Modificar / Modify
        self.indexModificar = self.archivo.index("end")  # Índice / Index
        self.archivo.add_command(label="Eliminar", command = self.eliminarUsuario)  # Eliminar / Delete
        self.indexEliminar = self.archivo.index("end")  # Índice / Index
        self.archivo.add_command(label="Salir", command = self.salir)  # Salir / Exit
        self.menus.add_cascade(label="Archivo", menu = self.archivo)  # Agrega menú / Adds menu
        self.tabla.bind("<<TreeviewSelect>>", self.seleccionFila)  # Evento fila / Row select event
        self.index = -1  # Índice vacío / Empty index
        self.roles()  # Aplica permisos / Apply roles

    def roles(self):  # Controla permisos / Role permissions
        if self.usuariologin == "admin":  # Admin total / Full access
            self.archivo.entryconfig(self.indexAgregar,state="normal")
            self.archivo.entryconfig(self.indexEliminar,state="normal")
            self.archivo.entryconfig(self.indexModificar,state="normal")
        elif self.usuariologin == "supervisor"or self.usuariologin=="Supervisor":  # Supervisor / Limited access
            self.archivo.entryconfig(self.indexAgregar,state="normal")
            self.archivo.entryconfig(self.indexEliminar,state="disable")
            self.archivo.entryconfig(self.indexModificar,state="disable")
        elif self.usuariologin == "encargado"or self.usuariologin=="Encargado":  # Encargado / Some access
            self.archivo.entryconfig(self.indexAgregar,state="disable")
            self.archivo.entryconfig(self.indexEliminar,state="normal")
            self.archivo.entryconfig(self.indexModificar,state="disable")

    def crearUsuario(self):  # Añade usuario / Adds user
        if len(self.usuario.get()) != 0 and len(self.password.get()) != 0:  # Valida campos / Validates fields
            con = sqlite3.connect("usuarios.db")  # Conecta / Connects
            cursor = con.cursor()  # Cursor / Cursor
            cursor.execute("INSERT INTO usuarios (usuario,password) VALUES (?,?)",(self.usuario.get(),self.password.get()))  # Inserta / Insert
            con.commit()  # Guarda / Save
            con.close()  # Cierra / Close
            self.borrarDatos("Usuario creado")  # Limpia e informa / Clears and informs
            self.actualizarTabla()  # Actualiza / Updates
        else:
            messagebox.showerror("Error","Faltan datos")  # Error / Error

    def modificarUsuario(self):  # Modifica usuario / Modifies user
        try:
            self.index = self.tabla.selection()[0]  # Obtiene fila / Gets row
        except:
            messagebox.showerror("Error","Elige un usuario")  # Error / Error
            return
        valores = self.tabla.item(self.index,"values")  # Datos fila / Row data
        id = valores[0]  # ID usuario / User ID
        if len(self.usuario.get()) != 0 and len(self.password.get()) != 0:  # Valida / Validate
            u = self.usuario.get()  # Nuevo usuario / New username
            p = self.password.get()  # Nueva pass / New password
            con = sqlite3.connect("usuarios.db")  # Conecta / Connect
            cursor = con.cursor()  # Cursor / Cursor
            cursor.execute("UPDATE usuarios SET usuario=?, password=? WHERE id=?",(u,p,id))  # Update / Update
            con.commit()  # Guarda / Save
            con.close()  # Cierra / Close
            self.actualizarTabla()  # Actualiza / Update
            self.borrarDatos("Usuario actualizado")  # Limpia / Clears
        else:
            messagebox.showerror("Error","Faltan datos")  # Error / Error

    def borrarDatos(self, mensaje):  # Limpia campos / Clears fields
        self.usuario.delete(0,END)  # Limpia user / Clears user
        self.password.delete(0,END)  # Limpia pass / Clears pass
        messagebox.showinfo("Correcto",mensaje)  # Mensaje / Message

    def eliminarUsuario(self):  # Elimina usuario / Deletes user
        try:
            self.index = self.tabla.selection()[0]  # Fila / Row
            valores = self.tabla.item(self.index,"values")  # Datos / Data
            id = valores[0]  # ID / ID
            usuario = valores[1]  # Usuario / Username
            if usuario == self.usuariologin:  # Evita auto-eliminar / Prevent self-delete
                messagebox.showerror("Error","No te puedes eliminar a ti mismo.")
            else:
                con = sqlite3.connect("usuarios.db")  # Conecta / Connects
                cursor = con.cursor()  # Cursor / Cursor
                cursor.execute("DELETE FROM usuarios WHERE id=?",(id))  # Borra / Delete
                con.commit()  # Guarda / Save
                con.close()  # Cierra / Close
                self.actualizarTabla()  # Actualiza / Update
                self.borrarDatos("Usuario eliminado")  # Limpia / Clears
        except:
            messagebox.showerror("Error","Selecciona una fila")  # Error / Error

    def actualizarTabla(self):  # Limpia y rellena / Refresh table
        for i in self.tabla.get_children():  # Recorre tabla / Loops table
            self.tabla.delete(i)  # Elimina fila / Deletes row
        self.mostrartable()  # Vuelve a mostrar / Show again

    def salir(self):  # Cierra ventanas / Closes windows
        self.dos.destroy()  # Cierra ventana 2 / Closes window 2
        self.ven.destroy()  # Cierra login / Closes login

    def seleccionFila(self, event):  # Selecciona fila / Select row
        try:
            self.index = self.tabla.selection()[0]  # Índice / Index
            valores = self.tabla.item(self.index,"values")  # Datos / Data
            self.usuario.delete(0,END)  # Limpia / Clears
            self.password.delete(0,END)  # Limpia / Clears
            self.usuario.insert(0,valores[1])  # Coloca usuario / Inserts user
            self.password.insert(0,valores[2])  # Coloca pass / Inserts pass
        except:
            return  # Ignora / Ignore

    def mostrartable(self):  # Carga tabla / Loads table
        con = sqlite3.connect("usuarios.db")  # Conecta / Connects
        cursor = con.cursor()  # Cursor / Cursor
        cursor.execute("SELECT * FROM usuarios")  # Consulta / Query
        for i in cursor.fetchall():  # Itera / Loops
            self.tabla.insert("",END,values=i)  # Inserta fila / Inserts row
        con.close()  # Cierra / Closes

    def mostrar(self):  # Crea campos y tabla / Creates fields and table
        self.us.config(text=f"Bienvenido\n{self.usuariologin}")  # Mensaje / Welcome message
        self.usuario = Entry(self.dos)  # Entrada usuario / User entry
        self.usuario.place(y=20,x=10)  # Posición / Position
        Label(self.dos, text="Escribe el usuario").place(y=0,x=10)  # Etiqueta / Label
        self.password = Entry(self.dos)  # Entrada pass / Password entry
        self.password.place(y=20,x=150)  # Posición / Position
        Label(self.dos, text="Contraseña").place(y=0,x=150)  # Etiqueta / Label
        columnas = ("ID","USUARIO","PASSWORD")  # Columnas / Columns
        self.tabla = ttk.Treeview(self.dos, columns=columnas, show="headings")  # Tabla / Table
        self.tabla.place(x=10, y=70, width=350, heigh=220)  # Posición / Position
        for col in columnas:  # Itera / Loops
            self.tabla.heading(col,text=col)  # Encabezado / Header
            self.tabla.column(col, anchor="center", width=30)  # Formato / Formatting
        scrolly = ttk.Scrollbar(self.ven,orient="vertical", command=self.tabla.yview)  # Scroll Y / Vertical scroll
        scrollx = ttk.Scrollbar(self.ven,orient="horizontal", command=self.tabla.xview)  # Scroll X / Horizontal scroll
        scrolly.place(x=350, y=100, height=170, width=20)  # Posición scroll Y / Position scroll Y
        scrollx.place(x=13, y=277, height=20, width=335)  # Posición scroll X / Position scroll X

if __name__ == "__main__":  # Inicio / Entry point
    crearBaseDatos()  # Crea BD / Create DB
    master = Tk()  # Ventana principal / Main window
    app = Principal(master)  # Instancia clase / Instantiate class
    app.inicio()  # Inicia UI / Starts UI
    master.mainloop()  # Loop / Mainloop

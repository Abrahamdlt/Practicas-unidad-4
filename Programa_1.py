from tkinter import *  # Importa módulo completo de Tkinter / Imports full Tkinter module
from tkinter import messagebox  # Importa cuadro de mensajes / Imports messagebox utility


class Principal():  # Define clase principal / Defines main class
    def __init__(self, master):  # Constructor recibe ventana raíz / Constructor receives root window
        self.ven = master  # Guarda ventana principal / Stores main window
        ancho = 250  # Ancho fijado / Fixed width
        alto = 200  # Alto fijado / Fixed height
        self.ven.title("Programa 1 - Parcial 3")  # Título de ventana / Sets window title
        ventana_alto = self.ven.winfo_screenmmwidth()  # Ancho pantalla mm / Gets screen width in mm
        ventana_ancho = self.ven.winfo_screenmmheight()  # Alto pantalla mm / Gets screen height in mm
        x = (ventana_alto // 2) - (ancho // 2)  # Calcula centro X / Calculates X center
        y = (ventana_ancho // 2) - (alto // 2)  # Calcula centro Y / Calculates Y center
        self.ven.geometry(f"{ancho}x{alto}+{x+500}+{y+250}")  # Posiciona ventana / Positions window

    def inicio(self):  # Crea widgets de inicio / Creates initial widgets
        Label(self.ven, text="Escribe un numero").place(x=55,y=20)  # Etiqueta primer número / Label for first number
        self.n1 = Entry(self.ven)  # Entrada primer número / Input for first number
        self.n1.place(x=50, y=50)  # Posiciona entrada / Places input
        Label(self.ven, text="Escribe otro numero").place(x=55,y=70)  # Etiqueta segundo número / Label for second number
        self.n2 = Entry(self.ven)  # Entrada segundo número / Input for second number
        self.n2.place(x=50, y=100)  # Posiciona entrada / Places input
        Button(self.ven, text="Enviar", width=16, command=self.enviar).place(x=50,y=140)  # Botón enviar / Send button
        Button(self.ven, text="Salir", width=16, command=self.salir).place(x=50,y=170)  # Botón salir / Exit button

    def enviar(self):  # Maneja envío / Handles send action
        try:  # Intenta convertir / Tries conversion
            n1 = int(self.n1.get())  # Obtiene primer número / Gets first number
            n2 = int(self.n2.get())  # Obtiene segundo número / Gets second number
            self.ven.withdraw()  # Oculta ventana principal / Hides main window
            otra = Toplevel(self.ven)  # Crea nueva ventana / Creates new window
            Ventana2(otra, self.ven, n1, n2)  # Instancia ventana 2 / Opens second window
            self.n1.delete(0,END)  # Limpia entrada 1 / Clears first input
            self.n2.delete(0,END)  # Limpia entrada 2 / Clears second input
        except ValueError:  # Si error de número / If number error
            messagebox.showerror("ERROR", "Algun dato no es numero.")  # Muestra error / Shows error
            self.n1.delete(0,END)  # Limpia entrada / Clears input
            self.n2.delete(0,END)  # Limpia entrada / Clears input

    def salir(self):  # Cierra ventana / Closes window
        self.ven.destroy()  # Destruye ventana / Destroys window


class Ventana2():  # Define segunda ventana / Defines second window
    def __init__(self, master, ven, a, b):  # Constructor recibe datos / Constructor receives data
        self.dos = master  # Guarda ventana 2 / Stores second window
        ancho = 250  # Ancho fijo / Fixed width
        alto = 200  # Alto fijo / Fixed height
        self.dos.title("Programa 1 - Parcial 3")  # Título ventana 2 / Sets title
        ventana_alto = self.dos.winfo_screenmmwidth()  # Ancho pantalla mm / Screen width mm
        ventana_ancho = self.dos.winfo_screenmmheight()  # Alto pantalla mm / Screen height mm
        x = (ventana_alto // 2) - (ancho // 2)  # Calcula X centro / Calculates X center
        y = (ventana_ancho // 2) - (alto // 2)  # Calcula Y centro / Calculates Y center
        self.dos.geometry(f"{ancho}x{alto}+{x+500}+{y+250}")  # Posiciona ventana / Positions window
        Label(self.dos, text="Hola mundo").place(x=50,y=50)  # Etiqueta ejemplo / Sample label
        Button(self.dos, text="Regresar", width=10, command=self.regresar).place(x=50,y=100)  # Botón regreso / Back button
        self.ven = ven  # Guarda ventana principal / Stores main window ref
        Button(self.dos, text="Sumar", width=10, command=self.sumar).place(x=50,y=50)  # Botón sumar / Sum button
        self.n1 = a  # Guarda número 1 / Stores number 1
        self.n2 = b  # Guarda número 2 / Stores number 2

    def regresar(self):  # Regresa a ventana principal / Returns to main window
        self.dos.destroy()  # Cierra ventana 2 / Closes window 2
        self.ven.deiconify()  # Muestra ventana principal / Shows main window

    def sumar(self):  # Suma y muestra / Adds and shows result
        messagebox.showinfo("La suma", f"La suma de {self.n1} + {self.n2} = {self.n1 + self.n2}")  # Muestra suma / Shows sum


if __name__ == "__main__":  # Punto de entrada / Entry point
    master = Tk()  # Crea ventana raíz / Creates root window
    app = Principal(master)  # Instancia clase principal / Instantiates main class
    app.inicio()  # Ejecuta interfaz / Runs interface
    master.mainloop()  # Inicia loop / Starts event loop

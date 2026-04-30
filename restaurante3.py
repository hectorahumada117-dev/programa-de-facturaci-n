from tkinter import *
import random
import datetime
from tkinter import filedialog, messagebox

# --- CONFIGURACIÓN DE PRECIOS ---
precios_comida = [15.5, 18.0, 22.5, 14.2, 12.0, 10.5, 11.5, 12.5]
precios_bebida = [1.5, 2.0, 2.5, 2.0, 5.0, 6.0, 3.5, 4.0]
precios_postres = [4.5, 3.0, 5.5, 4.0, 4.5, 6.0, 6.5, 5.5]

# Variable global para la calculadora
operador = ""


# --- FUNCIONES LÓGICAS ---

def click_boton(numero):
    global operador
    operador = operador + str(numero)
    visor_calculadora.delete(0, END)
    visor_calculadora.insert(END, operador)


def borrar():
    global operador
    operador = ""
    visor_calculadora.delete(0, END)


def obtener_resultado():
    global operador
    try:
        resultado = str(eval(operador.replace('x', '*')))
        visor_calculadora.delete(0, END)
        visor_calculadora.insert(END, resultado)
        operador = resultado
    except:
        messagebox.showerror("Error", "Operación no válida")
        borrar()


def revisar_check():
    # Gestionar estados de los cuadros de entrada
    for i, var in enumerate(variables_comida):
        if var.get() == 1:
            cuadros_comida[i].config(state=NORMAL)
        else:
            cuadros_comida[i].config(state=DISABLED)
            texto_comida[i].set('0')

    for i, var in enumerate(variables_bebida):
        if var.get() == 1:
            cuadros_bebida[i].config(state=NORMAL)
        else:
            cuadros_bebida[i].config(state=DISABLED)
            texto_bebida[i].set('0')

    for i, var in enumerate(variables_postres):
        if var.get() == 1:
            cuadros_postres[i].config(state=NORMAL)
        else:
            cuadros_postres[i].config(state=DISABLED)
            texto_postres[i].set('0')


def total():
    try:
        sub_total_comida = sum(p * float(c.get()) for p, c in zip(precios_comida, texto_comida))
        sub_total_bebida = sum(p * float(c.get()) for p, c in zip(precios_bebida, texto_bebida))
        sub_total_postre = sum(p * float(c.get()) for p, c in zip(precios_postres, texto_postres))

        subtotal = sub_total_comida + sub_total_bebida + sub_total_postre
        impuesto = subtotal * 0.16
        total_final = subtotal + impuesto

        var_costo_comida.set(f"$ {sub_total_comida:.2f}")
        var_costo_bebida.set(f"$ {sub_total_bebida:.2f}")
        var_costo_postre.set(f"$ {sub_total_postre:.2f}")
        var_subtotal.set(f"$ {subtotal:.2f}")
        var_impuesto.set(f"$ {impuesto:.2f}")
        var_total.set(f"$ {total_final:.2f}")
    except ValueError:
        messagebox.showwarning("Atención", "Por favor ingresa solo números en las cantidades")


def recibo():
    texto_recibo.delete('1.0', END)
    num_recibo = f"N# - {random.randint(1000, 9999)}"
    fecha = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")

    texto_recibo.insert(END, f"RECIBO: {num_recibo}\t{fecha}\n")
    texto_recibo.insert(END, "*" * 48 + "\n")
    texto_recibo.insert(END, "Items\t\tCant.\tCosto\n")
    texto_recibo.insert(END, "-" * 48 + "\n")

    def agregar_al_recibo(lista, variables, textos, precios):
        for i, (nombre, var, cant) in enumerate(zip(lista, variables, textos)):
            if var.get() == 1 and int(cant.get()) > 0:
                costo_item = int(cant.get()) * precios[i]
                texto_recibo.insert(END, f"{nombre[:10]}\t\t{cant.get()}\t$ {costo_item:.2f}\n")

    agregar_al_recibo(lista_comidas, variables_comida, texto_comida, precios_comida)
    agregar_al_recibo(lista_bebidas, variables_bebida, texto_bebida, precios_bebida)
    agregar_al_recibo(lista_postres, variables_postres, texto_postres, precios_postres)

    texto_recibo.insert(END, "-" * 48 + "\n")
    texto_recibo.insert(END, f"Subtotal:\t\t\t{var_subtotal.get()}\n")
    texto_recibo.insert(END, f"Impuestos:\t\t\t{var_impuesto.get()}\n")
    texto_recibo.insert(END, f"Total:\t\t\t{var_total.get()}\n")


def guardar():
    info_recibo = texto_recibo.get(1.0, END)
    archivo = filedialog.asksaveasfile(mode="w", defaultextension=".txt")
    archivo.write(info_recibo)
    archivo.close()
    messagebox.showinfo("informacion", "su recibo ha sido guardado")

def resetear():
    texto_recibo.delete('1.0', END)
    for t in texto_comida + texto_bebida + texto_postres: t.set('0')
    for v in variables_comida + variables_bebida + variables_postres: v.set(0)
    revisar_check()
    for v in [var_costo_comida, var_costo_bebida, var_costo_postre, var_subtotal, var_impuesto, var_total]: v.set('')


# --- INICIAR TKINTER ---
aplicacion = Tk()
aplicacion.title("Mi Restaurante - Sistema de Facturación")
aplicacion.config(bg="burlywood")

# Centrar ventana en pantalla
ancho_v, alto_v = 1250, 720
x_v = int((aplicacion.winfo_screenwidth() / 2) - (ancho_v / 2))
y_v = int((aplicacion.winfo_screenheight() / 2) - (alto_v / 2))
aplicacion.geometry(f"{ancho_v}x{alto_v}+{x_v}+{y_v}")
aplicacion.resizable(0, 0)

# --- ESTRUCTURA DE PANELES ---
panel_superior = Frame(aplicacion, bd=1, relief=FLAT, bg="burlywood")
panel_superior.pack(side=TOP, fill=X)
Label(panel_superior, text="Sistema de Facturación", fg="azure4", font=("Dosis", 45), bg="burlywood").pack()

# Contenedor central para agrupar izquierda y derecha con equilibrio
contenedor_principal = Frame(aplicacion, bg="burlywood")
contenedor_principal.pack(expand=True)

# Panel Izquierdo (Menú)
panel_izquierdo = Frame(contenedor_principal, bd=1, relief=FLAT)
panel_izquierdo.pack(side=LEFT, padx=20)

# Panel de Costos (dentro del izquierdo)
panel_costos = Frame(panel_izquierdo, bd=1, relief=FLAT, bg="azure4", padx=10, pady=10)
panel_costos.pack(side=BOTTOM, fill=X)

# Secciones del Menú
panel_comidas = LabelFrame(panel_izquierdo, text="Comida", font=("Dosis", 19, "bold"), bd=1, relief=FLAT, fg="azure4")
panel_comidas.pack(side=LEFT)
panel_bebidas = LabelFrame(panel_izquierdo, text="Bebidas", font=("Dosis", 19, "bold"), bd=1, relief=FLAT, fg="azure4")
panel_bebidas.pack(side=LEFT)
panel_postres = LabelFrame(panel_izquierdo, text="Postres", font=("Dosis", 19, "bold"), bd=1, relief=FLAT, fg="azure4")
panel_postres.pack(side=LEFT)

# Panel Derecho (Calculadora y Recibo)
panel_derecha = Frame(contenedor_principal, bd=1, relief=FLAT, bg="burlywood")
panel_derecha.pack(side=RIGHT, padx=20)

# --- CALCULADORA ---
panel_calculadora = Frame(panel_derecha, bd=1, relief=FLAT, bg="burlywood")
panel_calculadora.pack()
visor_calculadora = Entry(panel_calculadora, font=("Dosis", 16, "bold"), width=32, bd=1)
visor_calculadora.grid(row=0, column=0, columnspan=4, pady=5)

botones = ["7", "8", "9", "+", "4", "5", "6", "-", "1", "2", "3", "x", "R", "B", "0", "/"]
fila, col = 1, 0
for b in botones:
    comando = None
    if b == "R":
        comando = obtener_resultado
    elif b == "B":
        comando = borrar
    else:
        comando = lambda x=b: click_boton(x)

    Button(panel_calculadora, text=b, font=("Dosis", 16, "bold"), fg="white", bg="azure4",
           bd=1, width=7, command=comando).grid(row=fila, column=col)
    col += 1
    if col == 4: fila += 1; col = 0

# --- RECIBO ---
texto_recibo = Text(panel_derecha, font=("Dosis", 12, "bold"), bd=1, width=42, height=12)
texto_recibo.pack(pady=10)

# --- BOTONES DE ACCIÓN ---
panel_botones = Frame(panel_derecha, bg="burlywood")
panel_botones.pack()
acciones = [("Total", total), ("Recibo", recibo), ("Guardar", guardar), ("Resetear", resetear)]
for i, (txt, cmd) in enumerate(acciones):
    Button(panel_botones, text=txt, font=("Dosis", 13, "bold"), fg="white", bg="azure4",
           bd=1, width=9, command=cmd).grid(row=0, column=i, padx=2)

# --- GENERACIÓN DE ITEMS ---
lista_comidas = ["Pollo", "Cordero", "Salmon", "Merluza", "Kebab", "Pizza1", "Pizza2", "Pizza3"]
lista_bebidas = ["Agua", "Soda", "Jugo", "Cola", "Vino1", "Vino2", "Cerveza1", "Cerveza2"]
lista_postres = ["Helado", "Fruta", "Brownies", "Flan", "Mousse", "Pastel1", "Pastel2", "Pastel3"]

variables_comida, cuadros_comida, texto_comida = [], [], []
variables_bebida, cuadros_bebida, texto_bebida = [], [], []
variables_postres, cuadros_postres, texto_postres = [], [], []


def crear_items(panel, lista, variables, cuadros, textos):
    for i, item in enumerate(lista):
        var = IntVar()
        variables.append(var)
        Checkbutton(panel, text=item, font=("Dosis", 18, "bold"), variable=var,
                    command=revisar_check).grid(row=i, column=0, sticky=W)
        txt_var = StringVar(value="0")
        textos.append(txt_var)
        cuadro = Entry(panel, font=("Dosis", 18, "bold"), bd=1, width=6, state=DISABLED, textvariable=txt_var)
        cuadro.grid(row=i, column=1, padx=15, pady=2)
        cuadros.append(cuadro)


crear_items(panel_comidas, lista_comidas, variables_comida, cuadros_comida, texto_comida)
crear_items(panel_bebidas, lista_bebidas, variables_bebida, cuadros_bebida, texto_bebida)
crear_items(panel_postres, lista_postres, variables_postres, cuadros_postres, texto_postres)

# --- CAMPOS DE COSTO ---
var_costo_comida, var_costo_bebida, var_costo_postre = StringVar(), StringVar(), StringVar()
var_subtotal, var_impuesto, var_total = StringVar(), StringVar(), StringVar()


def crear_labels_costo(texto, fila, col, var):
    Label(panel_costos, text=texto, font=("Dosis", 12, "bold"), bg="azure4", fg="white").grid(row=fila, column=col,
                                                                                              sticky=W, padx=20)
    Entry(panel_costos, font=("Dosis", 12, "bold"), bd=1, width=10, state="readonly", textvariable=var).grid(row=fila,
                                                                                                             column=col + 1,
                                                                                                             padx=10)


crear_labels_costo("Costo Comida", 0, 0, var_costo_comida)
crear_labels_costo("Costo Bebida", 1, 0, var_costo_bebida)
crear_labels_costo("Costo Postres", 2, 0, var_costo_postre)
crear_labels_costo("Subtotal", 0, 2, var_subtotal)
crear_labels_costo("Impuestos", 1, 2, var_impuesto)
crear_labels_costo("Total", 2, 2, var_total)

aplicacion.mainloop()
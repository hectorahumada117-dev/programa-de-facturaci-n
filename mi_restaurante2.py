from tkinter import *

# iniciar tkinter
aplicacion = Tk()

# tamaños de la pantalla
aplicacion.geometry("1020x630+0+0")

# evitar maximizar
aplicacion.resizable(0, 0)

# titulo de la ventana
aplicacion.title("Mi Restaurante - Sistema de Facturación")

# color de fondo de la ventana
aplicacion.config(bg="burlywood")

# Panel superior
panel_superior = Frame(aplicacion, bd=1, relief=FLAT)
panel_superior.pack(side=TOP)

# etiqueta titulo
etiqueta_titulo = Label(panel_superior, text="Sistema de Facturación", fg="azure4",
                        font=("Dosis", 58), bg="burlywood", width=20)  # Ajustado width
etiqueta_titulo.grid(row=0, column=0)

# panel izquierdo
panel_izquierdo = Frame(aplicacion, bd=1, relief=FLAT)
panel_izquierdo.pack(side=LEFT)

# panel costos (Movido después de los otros para que no interfiera con el empaquetado side=LEFT)
panel_costos = Frame(panel_izquierdo, bd=1, relief=FLAT, bg="azure4")
panel_costos.pack(side=BOTTOM, fill=X)

# panel comidas
panel_comidas = LabelFrame(panel_izquierdo, text="Comida", font=("Dosis", 19, "bold"),
                           bd=1, relief=FLAT, fg="azure4")
panel_comidas.pack(side=LEFT)

# panel bebidas
panel_bebidas = LabelFrame(panel_izquierdo, text="Bebidas", font=("Dosis", 19, "bold"),
                           bd=1, relief=FLAT, fg="azure4")
panel_bebidas.pack(side=LEFT)

# panel postres
panel_postres = LabelFrame(panel_izquierdo, text="Postres", font=("Dosis", 19, "bold"),
                           bd=1, relief=FLAT, fg="azure4")
panel_postres.pack(side=LEFT)

# panel derecha
panel_derecha = Frame(aplicacion, bd=1, relief=FLAT)
panel_derecha.pack(side=RIGHT)

# panel calculadora
panel_calculadora = Frame(panel_derecha, bd=1, relief=FLAT, bg="Burlywood")
panel_calculadora.pack()

# panel recibo
panel_recibo = Frame(panel_derecha, bd=1, relief=FLAT, bg="Burlywood")
panel_recibo.pack()

# panel botones
panel_botones = Frame(panel_derecha, bd=1, relief=FLAT, bg="Burlywood")
panel_botones.pack()

# lista de productos
lista_comidas = ["pollo", "salmon", "pizza", "hotdogs", "carne", "puerco", "tacos"]
lista_bebidas = ["Agua", "Soda", "jugo", "cola", "vino1", "vino2", "cerveza"]
lista_postres = ["helado", "fruta", "brownies", "flan", "mousse", "pastel", "Donas"]

# --- GENERADORES ---

# Bebidas
variables_bebida = []
cuadros_bebida = []
texto_bebida = []
for i, bebida_nombre in enumerate(lista_bebidas):
    var = IntVar()
    variables_bebida.append(var)
    chk = Checkbutton(panel_bebidas, text=bebida_nombre.title(), font=("Dosis", 19, "bold"),
                      onvalue=1, offvalue=0, variable=var)
    chk.grid(row=i, column=0, sticky=W)
    txt_var = StringVar()
    txt_var.set("0")  # Valor inicial
    texto_bebida.append(txt_var)

    cuadro = Entry(panel_comidas, font=("Dosis", 18, "bold"), bd=1, width=6,
                   state=DISABLED, textvariable=txt_var)
    cuadro.grid(row=i, column=1)
    cuadros_bebida.append(cuadro)
    cuadro = Entry(panel_bebidas, font=("Dosis", 18, "bold"), bd=1, width=6,
                   state=DISABLED, textvariable=txt_var)
    cuadro.grid(row=i, column=1)
    cuadros_bebida.append(cuadro)

# Comidas (Con corrección de Entry)
variables_comida = []
cuadros_comida = []
texto_comida = []
for i, comida_nombre in enumerate(lista_comidas):
    # Checkbutton
    var = IntVar()
    variables_comida.append(var)
    chk = Checkbutton(panel_comidas, text=comida_nombre.title(), font=("Dosis", 19, "bold"),
                      onvalue=1, offvalue=0, variable=var)
    chk.grid(row=i, column=0, sticky=W)

    # Entry (Cuadros de entrada)
    txt_var = StringVar()
    txt_var.set("0")  # Valor inicial
    texto_comida.append(txt_var)

    cuadro = Entry(panel_comidas, font=("Dosis", 18, "bold"), bd=1, width=6,
                   state=DISABLED, textvariable=txt_var)
    cuadro.grid(row=i, column=1)
    cuadros_comida.append(cuadro)
    cuadro = Entry(panel_comidas, font=("Dosis", 18, "bold"), bd=1, width=6,
                   state=DISABLED, textvariable=txt_var)
    cuadro.grid(row=i, column=1)
    cuadros_bebida.append(cuadro)

# Postres
variables_postres = []
cuadros_postres = []
texto_postres = []
for i, postre_nombre in enumerate(lista_postres):
    var = IntVar()
    variables_postres.append(var)
    chk = Checkbutton(panel_postres, text=postre_nombre.title(), font=("Dosis", 19, "bold"),
                      onvalue=1, offvalue=0, variable=var)
    chk.grid(row=i, column=0, sticky=W)

    txt_var = StringVar()
    txt_var.set("0")  # Valor inicial
    texto_postres.append(txt_var)

    cuadro = Entry(panel_postres, font=("Dosis", 18, "bold"), bd=1, width=6,
                   state=DISABLED, textvariable=txt_var)
    cuadro.grid(row=i, column=1)
    cuadros_postres.append(cuadro)

# variables
var_costo_comida = StringVar()
var_costo_bebida = StringVar()
var_costo_postre = StringVar()
var_subtotal = StringVar()
var_impuesto = StringVar()
var_total = StringVar()


# etiquetas de costo y campos de entrada
etiqueta_costo_comida = Label(panel_costos,
                              text="Costo Comida",
                              font=("Dosis",12,"bold"),
                              bg="azure4",
                              fg="white")
etiqueta_costo_comida.grid(row=0, column=0, padx=41)

texto_costo_comida = Entry(panel_costos,
                           font=("Dosis",12,"bold"),
                           bd=1,
                           width=10,
                           state="readonly",
                           textvariable=var_costo_comida)

etiqueta_costo_comida.grid(row=0, column=1, padx=41)

# panel de costos bebida

etiqueta_costo_bebida = Label(panel_costos,
                              text="Costo Bebida",
                              font=("Dosis",12,"bold"),
                              bg="azure4",
                              fg="white")
etiqueta_costo_bebida.grid(row=1, column=1, padx=41)

texto_costo_bebida = Entry(panel_costos,
                           font=("Dosis",12,"bold"),
                           bd=1,
                           width=10,
                           state="readonly",
                           textvariable=var_costo_bebida)

etiqueta_costo_bebida.grid(row=1, column=1, padx=41)

# panel de costos postres

etiqueta_costo_postres = Label(panel_costos,
                              text="Costo Postres",
                              font=("Dosis",12,"bold"),
                              bg="azure4",
                              fg="white")
etiqueta_costo_postres.grid(row=2, column=1, padx=41)

texto_costo_postres = Entry(panel_costos,
                           font=("Dosis",12,"bold"),
                           bd=1,
                           width=10,
                           state="readonly",
                           textvariable=var_costo_postre)

etiqueta_costo_postres.grid(row=2, column=1, padx=41)

# panel de costos Subtotal

etiqueta_subtotal = Label(panel_costos,
                              text="Subtotal",
                              font=("Dosis",12,"bold"),
                              bg="azure4",
                              fg="white")
etiqueta_subtotal.grid(row=0, column=2,padx=41)

texto_costo_postres = Entry(panel_costos,
                           font=("Dosis",12,"bold"),
                           bd=1,
                           width=10,
                           state="readonly",
                           textvariable=var_subtotal)

etiqueta_subtotal.grid(row=0, column=3, padx=41)

# panel de costos de impuesto

etiqueta_impuesto = Label(panel_costos,
                              text="Impuestos",
                              font=("Dosis",12,"bold"),
                              bg="azure4",
                              fg="white")
etiqueta_impuesto.grid(row=0, column=2, padx=41)

texto_costo_postres = Entry(panel_costos,
                           font=("Dosis",12,"bold"),
                           bd=1,
                           width=10,
                           state="readonly",
                           textvariable=var_impuesto)

etiqueta_impuesto.grid(row=1, column=3, padx=41)

# panel de costos para Total

etiqueta_total = Label(panel_costos,
                              text="Total",
                              font=("Dosis",12,"bold"),
                              bg="azure4",
                              fg="white")
etiqueta_total.grid(row=2, column=3, padx=41)

texto_costo_postres = Entry(panel_costos,
                           font=("Dosis",12,"bold"),
                           bd=1,
                           width=10,
                           state="readonly",
                           textvariable=var_total)

etiqueta_total.grid(row=2, column=3, padx=41)






# mantener ventana abierta
aplicacion.mainloop()



import tkinter as tk
from tkinter import messagebox

# Colores
COLOR_PRINCIPAL = "#00e5e5"
COLOR_FONDO = "#e0e0e0"  # gris un poco más oscuro

# Definición de funciones
def limpiar_campos():
    tbNombre.delete(0, tk.END)
    tbApellidos.delete(0, tk.END)
    tbEdad.delete(0, tk.END)
    tbEstatura.delete(0, tk.END)
    tbTelefono.delete(0, tk.END)
    var_genero.set(0)

def borrar_fun():
    limpiar_campos()

def guardar_valores():
    nombres = tbNombre.get()
    apellidos = tbApellidos.get()
    edad = tbEdad.get()
    estatura = tbEstatura.get()
    telefono = tbTelefono.get()

    # Género
    genero = ""
    if var_genero.get() == 1:
        genero = "Hombre"
    elif var_genero.get() == 2:
        genero = "Mujer"

    # Cadena con los datos
    datos = (
        f"Nombres: {nombres}\n"
        f"Apellidos: {apellidos}\n"
        f"Edad: {edad} años\n"
        f"Estatura: {estatura}\n"
        f"Teléfono: {telefono}\n"
        f"Género: {genero}\n"
    )

    # Guardar en archivo
    with open("datos.txt", "a", encoding="utf-8") as archivo:
        archivo.write(datos + "\n")

    # Mostrar confirmación
    messagebox.showinfo("Información", "Datos guardados con éxito:\n\n" + datos)

    # Limpiar campos
    limpiar_campos()

# Ventana principal
ventana = tk.Tk()
ventana.geometry("400x550")
ventana.title("Formulario Elegante")
ventana.configure(bg=COLOR_FONDO)

var_genero = tk.IntVar()

# Estilos comunes
def crear_label(texto):
    return tk.Label(
        ventana,
        text=texto,
        bg=COLOR_FONDO,
        fg="#333333",
        font=("Segoe UI", 11, "bold")
    )

def crear_entry():
    return tk.Entry(
        ventana,
        font=("Segoe UI", 10),
        bd=2,
        relief="flat",
        highlightbackground=COLOR_PRINCIPAL,
        highlightcolor=COLOR_PRINCIPAL,
        highlightthickness=1
    )

# Encabezado
titulo = tk.Label(
    ventana,
    text="Formulario de Registro",
    bg=COLOR_FONDO,
    fg=COLOR_PRINCIPAL,
    font=("Segoe UI", 16, "bold")
)
titulo.pack(pady=20)

# Labels y Entrys
lbNombre = crear_label("Nombres:")
lbNombre.pack(pady=(10, 0))
tbNombre = crear_entry()
tbNombre.pack(pady=5, ipadx=5, ipady=3)

lbApellidos = crear_label("Apellidos:")
lbApellidos.pack(pady=(10, 0))
tbApellidos = crear_entry()
tbApellidos.pack(pady=5, ipadx=5, ipady=3)

lbTelefono = crear_label("Teléfono:")
lbTelefono.pack(pady=(10, 0))
tbTelefono = crear_entry()
tbTelefono.pack(pady=5, ipadx=5, ipady=3)

lbEdad = crear_label("Edad:")
lbEdad.pack(pady=(10, 0))
tbEdad = crear_entry()
tbEdad.pack(pady=5, ipadx=5, ipady=3)

lbEstatura = crear_label("Estatura:")
lbEstatura.pack(pady=(10, 0))
tbEstatura = crear_entry()
tbEstatura.pack(pady=5, ipadx=5, ipady=3)

# Género
lbGenero = crear_label("Género:")
lbGenero.pack(pady=(10, 0))
rbHombre = tk.Radiobutton(
    ventana, text="Hombre", variable=var_genero, value=1,
    bg=COLOR_FONDO, fg="#000", selectcolor=COLOR_PRINCIPAL, font=("Segoe UI", 10)
)
rbHombre.pack()
rbMujer = tk.Radiobutton(
    ventana, text="Mujer", variable=var_genero, value=2,
    bg=COLOR_FONDO, fg="#000", selectcolor=COLOR_PRINCIPAL, font=("Segoe UI", 10)
)
rbMujer.pack()

# Botones
btnBorrar = tk.Button(
    ventana, text="Borrar valores", command=borrar_fun,
    bg="#ffffff", fg="#000", font=("Segoe UI", 10, "bold"),
    relief="flat", bd=2, activebackground=COLOR_PRINCIPAL
)
btnBorrar.pack(pady=15, ipadx=10, ipady=5)

btnGuardar = tk.Button(
    ventana, text="Guardar", command=guardar_valores,
    bg=COLOR_PRINCIPAL, fg="#ffffff", font=("Segoe UI", 10, "bold"),
    relief="flat", bd=2, activebackground="#00cccc"
)
btnGuardar.pack(pady=5, ipadx=10, ipady=5)

# Ejecutar ventana
ventana.mainloop()

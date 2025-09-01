import tkinter as tk
from tkinter import ttk, messagebox

def actualizar_combo_a(event):
    """Actualiza el ComboBox 'A' para que no muestre la misma opcion que 'De'."""
    seleccion = combo_de.get()
    opciones = ["Celsius", "Fahrenheit", "Kelvin"]
    opciones.remove(seleccion)  # quitamos la opción elegida
    combo_a["values"] = opciones
    combo_a.set("")  # reseteamos la selección anterior

def convertir_temperatura():
    try:
        valor = float(entry_valor.get())
        de = combo_de.get()
        a = combo_a.get()

        if de == "" or a == "":
            messagebox.showwarning("Error", "Selecciona las unidades de conversion.")
            return

        resultado = convertir(valor, de, a)
        lbl_resultado.config(text=f"{valor} {de} = {resultado:.2f} {a}")

    except ValueError:
        messagebox.showerror("Error", "Por favor ingresa un numero valido.")

def convertir(valor, de, a):
    # Paso 1: convertir a Celsius
    if de == "Celsius":
        celsius = valor
    elif de == "Fahrenheit":
        celsius = (valor - 32) * 5 / 9
    else:  # Kelvin
        celsius = valor - 273.15

    # Paso 2: de Celsius a destino
    if a == "Celsius":
        return celsius
    elif a == "Fahrenheit":
        return (celsius * 9 / 5) + 32
    else:  # Kelvin
        return celsius + 273.15

def limpiar():
    entry_valor.delete(0, tk.END)
    lbl_resultado.config(text="")
    combo_de.set("")
    combo_a.set("")
    combo_a["values"] = ["Celsius", "Fahrenheit", "Kelvin"]

# Crear ventana
ventana = tk.Tk()
ventana.title("Conversor de Temperatura")
ventana.geometry("350x220")
ventana.resizable(False, False)

# Widgets
tk.Label(ventana, text="Valor:").grid(row=0, column=0, padx=10, pady=10)

entry_valor = tk.Entry(ventana)
entry_valor.grid(row=0, column=1, padx=10, pady=10)

tk.Label(ventana, text="De:").grid(row=1, column=0, padx=10, pady=10)
combo_de = ttk.Combobox(ventana, values=["Celsius", "Fahrenheit", "Kelvin"], state="readonly")
combo_de.grid(row=1, column=1, padx=10, pady=10)
combo_de.bind("<<ComboboxSelected>>", actualizar_combo_a)  # evento al seleccionar

tk.Label(ventana, text="A:").grid(row=2, column=0, padx=10, pady=10)
combo_a = ttk.Combobox(ventana, values=["Celsius", "Fahrenheit", "Kelvin"], state="readonly")
combo_a.grid(row=2, column=1, padx=10, pady=10)

btn_convertir = tk.Button(ventana, text="Convertir", command=convertir_temperatura)
btn_convertir.grid(row=3, column=0, padx=10, pady=10)

btn_limpiar = tk.Button(ventana, text="Limpiar", command=limpiar)
btn_limpiar.grid(row=3, column=1, padx=10, pady=10)

lbl_resultado = tk.Label(ventana, text="", font=("Arial", 12), fg="blue")
lbl_resultado.grid(row=4, column=0, columnspan=2, pady=20)

# Ejecutar ventana
ventana.mainloop()
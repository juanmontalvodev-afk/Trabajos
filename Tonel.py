#Hacer mesas, sistema de inventario, suma de productos en cada mesa,suma al final de cada dia al hacer cierre de caja 
import tkinter as tk
from tkinter import messagebox

# INVENTARIO
inventario = {
    "aguardiente": {"precio": 30000, "stock": 20},
    "ron": {"precio": 40000, "stock": 15},
    "cerveza": {"precio": 5000, "stock": 50},
    "whisky": {"precio": 80000, "stock": 10},
    "tequila": {"precio": 70000, "stock": 8}
}

# MESAS
mesas = {
    1: [],
    2: [],
    3: [],
    4: []
}

IVA = 0.05

# FUNCIONES
def mostrar_inventario():
    texto = ""
    for p, d in inventario.items():
        texto += f"{p} - ${d['precio']} - Stock: {d['stock']}\n"
    messagebox.showinfo("Inventario", texto)

def agregar_producto():
    try:
        mesa = int(entry_mesa.get())
        producto = entry_producto.get().lower()
        cantidad = int(entry_cantidad.get())

        if producto in inventario:
            if inventario[producto]["stock"] >= cantidad:
                inventario[producto]["stock"] -= cantidad
                mesas[mesa].append((producto, cantidad))
                messagebox.showinfo("Éxito", "Producto agregado")
            else:
                messagebox.showerror("Error", "Sin stock")
        else:
            messagebox.showerror("Error", "Producto no existe")
    except:
        messagebox.showerror("Error", "Datos inválidos")

def mostrar_factura():
    try:
        mesa = int(entry_mesa.get())
        total = 0
        detalle = ""

        for producto, cantidad in mesas[mesa]:
            precio = inventario[producto]["precio"]
            subtotal = precio * cantidad
            detalle += f"{producto} x{cantidad} = ${subtotal}\n"
            total += subtotal

        iva_total = total * IVA
        total_final = total + iva_total

        factura = f"""
        --- FACTURA MESA {mesa} ---
        
        {detalle}
        
        Subtotal: ${total}
        IVA (19%): ${iva_total}
        TOTAL: ${total_final}
        """

        messagebox.showinfo("Factura", factura)

    except:
        messagebox.showerror("Error", "Mesa inválida")

# INTERFAZ
ventana = tk.Tk()
ventana.title("Sistema de Bar 🍻")
ventana.geometry("400x400")

tk.Label(ventana, text="Número de Mesa").pack()
entry_mesa = tk.Entry(ventana)
entry_mesa.pack()

tk.Label(ventana, text="Producto").pack()
entry_producto = tk.Entry(ventana)
entry_producto.pack()

tk.Label(ventana, text="Cantidad").pack()
entry_cantidad = tk.Entry(ventana)
entry_cantidad.pack()

tk.Button(ventana, text="Ver Inventario", command=mostrar_inventario).pack(pady=5)
tk.Button(ventana, text="Agregar Producto", command=agregar_producto).pack(pady=5)
tk.Button(ventana, text="Ver Factura", command=mostrar_factura).pack(pady=5)

ventana.mainloop()
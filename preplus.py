import customtkinter as ctk
from tkinter import messagebox
import json
import os

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

ARCHIVO = "usuarios.json"

if not os.path.exists(ARCHIVO):
    with open(ARCHIVO, "w") as f:
        json.dump({}, f)

# ---------------- DATA ----------------
def cargar_usuarios():
    with open(ARCHIVO, "r") as f:
        return json.load(f)

def guardar_usuarios():
    with open(ARCHIVO, "w") as f:
        json.dump(usuarios, f, indent=4)

# Formato de dinero tipo 10.000
def formatear_dinero(valor):
    return f"{int(valor):,}".replace(",", ".")

usuarios = cargar_usuarios()
usuario_actual = None

# ---------------- FUNCIONES ----------------

def registrar():
    user = entry_user.get()
    pwd = entry_pass.get()

    if user in usuarios:
        messagebox.showerror("Error", "Usuario ya existe")
        return

    usuarios[user] = {"contraseña": pwd, "saldo": 0, "gastos": []}
    guardar_usuarios()
    messagebox.showinfo("Éxito", "Usuario registrado")


def login():
    global usuario_actual
    user = entry_user.get()
    pwd = entry_pass.get()

    if user in usuarios and usuarios[user]["contraseña"] == pwd:
        usuario_actual = user
        mostrar_menu()
    else:
        messagebox.showerror("Error", "Datos incorrectos")


def agregar_ingreso():
    try:
        monto = float(entry_dato.get())
        usuarios[usuario_actual]["saldo"] += monto
        guardar_usuarios()
        actualizar_info()
        entry_dato.delete(0, "end")
    except:
        messagebox.showerror("Error", "Valor inválido")


def agregar_gasto():
    try:
        monto = float(entry_dato.get())
        if monto > usuarios[usuario_actual]["saldo"]:
            messagebox.showerror("Error", "Saldo insuficiente")
            return

        usuarios[usuario_actual]["saldo"] -= monto
        guardar_usuarios()
        actualizar_info()
        entry_dato.delete(0, "end")
    except:
        messagebox.showerror("Error", "Valor inválido")


def gastos_libres():
    saldo = usuarios[usuario_actual]["saldo"]

    ventana = ctk.CTkToplevel(root)
    ventana.title("Gastos libres")

    def calcular(p):
        permitido = saldo * p
        messagebox.showinfo("Resultado", f"Puedes gastar: ${formatear_dinero(permitido)}")

    ctk.CTkLabel(ventana, text=f"Saldo: ${formatear_dinero(saldo)}").pack(pady=10)
    ctk.CTkButton(ventana, text="10%", command=lambda: calcular(0.10)).pack(pady=5)
    ctk.CTkButton(ventana, text="20%", command=lambda: calcular(0.20)).pack(pady=5)


def actualizar_info():
    saldo = usuarios[usuario_actual]["saldo"]
    label_info.configure(text=f"{usuario_actual} | ${formatear_dinero(saldo)}")


def mostrar_menu():
    frame_login.pack_forget()
    frame_menu.pack(fill="both", expand=True)
    actualizar_info()

# ---------------- UI ----------------

root = ctk.CTk()
root.geometry("500x500")
root.title("Gestor Pro")

# -------- LOGIN --------
frame_login = ctk.CTkFrame(root)
frame_login.pack(fill="both", expand=True)

card = ctk.CTkFrame(frame_login, corner_radius=20, width=320, height=260)
card.place(relx=0.5, rely=0.5, anchor="center")
card.pack_propagate(False)

entry_user = ctk.CTkEntry(card, placeholder_text="Usuario", width=220)
entry_user.pack(pady=10)

entry_pass = ctk.CTkEntry(card, placeholder_text="Contraseña", show="*", width=220)
entry_pass.pack(pady=10)

ctk.CTkButton(card, text="Iniciar sesión", command=login).pack(pady=5)
ctk.CTkButton(card, text="Registrarse", command=registrar).pack(pady=5)

# -------- MENU --------
frame_menu = ctk.CTkFrame(root)

label_info = ctk.CTkLabel(frame_menu, text="", font=("Arial", 16))
label_info.pack(pady=15)

entry_dato = ctk.CTkEntry(frame_menu, placeholder_text="Ingresa monto", width=220)
entry_dato.pack(pady=10)

panel = ctk.CTkFrame(frame_menu)
panel.pack(pady=20)

btn_ingreso = ctk.CTkButton(panel, text="Ingreso", command=agregar_ingreso, width=120, height=60)
btn_ingreso.grid(row=0, column=0, padx=10, pady=10)

btn_gasto = ctk.CTkButton(panel, text="Gasto", command=agregar_gasto, width=120, height=60)
btn_gasto.grid(row=0, column=1, padx=10, pady=10)

btn_libre = ctk.CTkButton(panel, text="Libre", command=gastos_libres, width=120, height=60)
btn_libre.grid(row=1, column=0, padx=10, pady=10)

btn_salir = ctk.CTkButton(panel, text="Salir", command=root.quit, width=120, height=60)
btn_salir.grid(row=1, column=1, padx=10, pady=10)

root.mainloop()

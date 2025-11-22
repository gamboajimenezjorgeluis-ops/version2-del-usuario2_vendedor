import tkinter as tk
from tkinter import ttk, messagebox

# ==========================================
# BASE DE DATOS SIMPLIFICADA (ARREGLOS)
# ==========================================

productos = ["Llantas MTB", "Cadena Shimano", "Asiento ProRide"]
cantidades = [10, 5, 7]
precios = [350, 420, 299]

# Ahora los pedidos incluirán un total calculado
historial_pedidos = [
    "Pedido #001 - Juan Pérez - 2 Llantas MTB - Total: $700",
    "Pedido #002 - Carlos Ruiz - 1 Asiento ProRide - Total: $299",
]

# Ventas con productos reales
historial_ventas = [
    ["Llantas MTB", 2],
    ["Cadena Shimano", 1]
]


# ==========================================
# FUNCIONES GENERALES
# ==========================================

def limpiar_frame(frame):
    for w in frame.winfo_children():
        w.destroy()


# ==========================================
# INTERFAZ: INICIO
# ==========================================

def mostrar_inicio(frame, nombre_vendedor, codigo_vendedor, correo):
    limpiar_frame(frame)
    tk.Label(frame, text="BIENVENIDO", font=("Arial Black", 18), bg="white", fg="#333").pack(pady=15)
    tk.Label(frame, text=f"Vendedor: {nombre_vendedor}", font=("Arial", 14), bg="white").pack(pady=5)
    tk.Label(frame, text=f"ID de vendedor: {codigo_vendedor}", font=("Arial", 12), bg="white").pack(pady=5)
    tk.Label(frame, text=f"Correo: {correo}", font=("Arial", 12), bg="white").pack(pady=5)
    tk.Label(frame, text="SalasRefaction", font=("Arial Black", 18), bg="white", fg="#1a1a1a").pack(pady=20)
    tk.Label(frame, text="Sonrisas por nuestra calidad y seguridad", font=("Arial", 12, "italic"), bg="white", fg="#444").pack(pady=5)
    tk.Label(frame, text="Desde 2025 ofreciendo calidad en refacciones", font=("Arial", 11), bg="white", fg="#555").pack(pady=10)


# ==========================================
# INTERFAZ: PEDIDOS
# ==========================================

def mostrar_historial_pedidos(frame):
    limpiar_frame(frame)
    tk.Label(frame, text="HISTORIAL DE PEDIDOS", font=("Arial", 14, "bold"), bg="white").pack(pady=10)
    for pedido in historial_pedidos:
        tk.Label(frame, text=pedido, bg="white", anchor="w").pack(fill="x", padx=20)


# ==========================================
# INTERFAZ: INVENTARIO
# ==========================================

def mostrar_inventario(frame):
    limpiar_frame(frame)
    tk.Label(frame, text="INVENTARIO DE PRODUCTOS", font=("Arial", 14, "bold"), bg="white").pack(pady=10)
    for i in range(len(productos)):
        tk.Label(frame, text=f"{productos[i]} - Cantidad: {cantidades[i]} - Precio: ${precios[i]}",
                 bg="white", anchor="w").pack(fill="x", padx=20)


# ==========================================
# INTERFAZ: MODIFICAR PRECIOS
# ==========================================

def modificar_precios(frame):
    limpiar_frame(frame)
    tk.Label(frame, text="MODIFICAR PRECIOS", font=("Arial", 14, "bold"), bg="white").pack(pady=10)

    lista = tk.Listbox(frame, width=50)
    lista.pack()

    def actualizar():
        lista.delete(0, tk.END)
        for i in range(len(productos)):
            lista.insert(tk.END, f"{productos[i]} - ${precios[i]} - Cant: {cantidades[i]}")

    actualizar()

    tk.Label(frame, text="Nuevo precio:", bg="white").pack()
    entrada = tk.Entry(frame, width=15)
    entrada.pack()

    def cambiar():
        sel = lista.curselection()
        if not sel:
            messagebox.showwarning("Error", "Selecciona un producto")
            return
        if not entrada.get().isdigit():
            messagebox.showwarning("Error", "Ingresa un precio válido")
            return

        index = sel[0]
        precios[index] = int(entrada.get())
        actualizar()
        messagebox.showinfo("OK", "Precio actualizado")

    ttk.Button(frame, text="Cambiar precio", command=cambiar).pack(pady=5)


# ==========================================
# INTERFAZ: AGREGAR PRODUCTO
# ==========================================

def agregar_productos(frame):
    limpiar_frame(frame)

    tk.Label(frame, text="AGREGAR PRODUCTO", font=("Arial", 14, "bold"), bg="white").pack(pady=10)

    columnas = ("Producto", "Cantidad", "Precio")
    tabla = ttk.Treeview(frame, columns=columnas, show="headings", height=10)
    tabla.heading("Producto", text="Producto")
    tabla.heading("Cantidad", text="Cantidad")
    tabla.heading("Precio", text="Precio")
    tabla.pack(pady=10)

    def actualizar_tabla():
        tabla.delete(*tabla.get_children())
        for i in range(len(productos)):
            tabla.insert("", tk.END, values=(productos[i], cantidades[i], f"${precios[i]}"))

    actualizar_tabla()

    cont = tk.Frame(frame, bg="white")
    cont.pack(pady=10)

    tk.Label(cont, text="Nombre:", bg="white").grid(row=0, column=0, padx=5)
    entrada_nombre = tk.Entry(cont, width=25)
    entrada_nombre.grid(row=0, column=1)

    tk.Label(cont, text="Cantidad:", bg="white").grid(row=1, column=0, padx=5)
    entrada_cantidad = tk.Entry(cont, width=25)
    entrada_cantidad.grid(row=1, column=1)

    tk.Label(cont, text="Precio:", bg="white").grid(row=2, column=0, padx=5)
    entrada_precio = tk.Entry(cont, width=25)
    entrada_precio.grid(row=2, column=1)

    def agregar():
        nombre = entrada_nombre.get().strip()
        cantidad = entrada_cantidad.get().strip()
        precio = entrada_precio.get().strip()

        if nombre == "" or cantidad == "" or precio == "":
            messagebox.showwarning("Aviso", "Completa todos los campos")
            return

        if not cantidad.isdigit() or not precio.isdigit():
            messagebox.showwarning("Aviso", "Cantidad y precio deben ser números.")
            return

        productos.append(nombre)
        cantidades.append(int(cantidad))
        precios.append(int(precio))

        actualizar_tabla()
        messagebox.showinfo("OK", f"Producto '{nombre}' agregado.")

        entrada_nombre.delete(0, tk.END)
        entrada_cantidad.delete(0, tk.END)
        entrada_precio.delete(0, tk.END)

    ttk.Button(frame, text="Agregar producto", command=agregar).pack(pady=10)


# ==========================================
# INTERFAZ: DESCUENTOS (AHORA A PEDIDOS)
# ==========================================

def aplicar_descuento_simple(frame):
    limpiar_frame(frame)

    tk.Label(frame, text="DESCUENTOS A PEDIDOS",
             font=("Arial", 14, "bold"), bg="white").pack(pady=10)

    # Mostrar pedidos con su total
    tk.Label(frame, text="PEDIDOS:", font=("Arial", 12, "bold"), bg="white").pack(anchor="w", padx=10)

    for i, pedido in enumerate(historial_pedidos, start=1):
        tk.Label(frame, text=f"{i}. {pedido}", bg="white", anchor="w").pack(fill="x", padx=20)

    tk.Label(frame, text="Número de pedido:", bg="white").pack(pady=3)
    entrada_idx = tk.Entry(frame, width=10)
    entrada_idx.pack()

    tk.Label(frame, text="Descuento %:", bg="white").pack(pady=3)
    entrada_desc = tk.Entry(frame, width=10)
    entrada_desc.pack()

    info = tk.Label(frame, text="", bg="white", font=("Arial", 11))
    info.pack(pady=8)

    def aplicar():
        if not entrada_idx.get().isdigit():
            messagebox.showwarning("Error", "Número de pedido inválido")
            return

        if not entrada_desc.get().isdigit():
            messagebox.showwarning("Error", "Descuento inválido")
            return

        idx = int(entrada_idx.get())
        porc = int(entrada_desc.get())

        if idx < 1 or idx > len(historial_pedidos):
            messagebox.showwarning("Error", "Ese pedido no existe")
            return

        pedido = historial_pedidos[idx - 1]

        # Extraer total
        total_actual = int(pedido.split("Total: $")[1])
        descuento = total_actual * porc // 100
        nuevo_total = total_actual - descuento

        # reconstruir texto
        partes = pedido.split("Total:")
        nuevo_texto = f"{partes[0]}Total: ${nuevo_total}"

        historial_pedidos[idx - 1] = nuevo_texto

        info.config(text=f"Pedido #{idx}\nTotal anterior: ${total_actual}\n"
                         f"Descuento: {porc}% (-${descuento})\n"
                         f"Nuevo total: ${nuevo_total}")

        messagebox.showinfo("OK", "Descuento aplicado al pedido")

        mostrar_historial_pedidos(frame)

    ttk.Button(frame, text="Aplicar descuento", command=aplicar).pack(pady=10)


# ==========================================
# INTERFAZ: VENTAS
# ==========================================

def mostrar_historial_ventas(frame):
    limpiar_frame(frame)
    tk.Label(frame, text="HISTORIAL DE VENTAS", font=("Arial", 14, "bold"), bg="white").pack(pady=10)

    for venta in historial_ventas:
        prod, cant = venta
        if prod in productos:
            index = productos.index(prod)
            total = precios[index] * cant
            texto = f"{prod} x {cant}  =  ${total}"
        else:
            texto = f"{prod} x {cant}"

        tk.Label(frame, text=texto, bg="white", anchor="w").pack(fill="x", padx=20)


# ==========================================
# INICIO DE SESIÓN
# ==========================================

def iniciar_sesion():
    login = tk.Tk()
    login.title("Inicio de Sesión - SalasRefaction")
    login.geometry("350x380")
    login.configure(bg="white")

    tk.Label(login, text="Bienvenido", font=("Arial Black", 18), bg="white").pack(pady=10)
    tk.Label(login, text="Ingresa tus datos de vendedor", font=("Arial", 11), bg="white").pack(pady=5)

    tk.Label(login, text="Nombre:", bg="white").pack()
    entrada_nombre = tk.Entry(login, width=25)
    entrada_nombre.pack(pady=5)

    tk.Label(login, text="ID de vendedor:", bg="white").pack()
    entrada_id = tk.Entry(login, width=25)
    entrada_id.pack(pady=5)

    tk.Label(login, text="Correo:", bg="white").pack()
    entrada_correo = tk.Entry(login, width=25)
    entrada_correo.pack(pady=5)

    def entrar():
        nombre = entrada_nombre.get().strip()
        codigo = entrada_id.get().strip()
        correo = entrada_correo.get().strip()
        if nombre == "" or codigo == "" or correo == "":
            messagebox.showwarning("Error", "Completa todos los campos")
            return
        if codigo != "123928":
            messagebox.showerror("Error", "ID incorrecto")
            return
        login.destroy()
        ventana_principal(nombre, codigo, correo)

    tk.Button(login, text="Entrar", bg="#4CAF50", fg="white", width=15, command=entrar).pack(pady=20)
    login.mainloop()


# ==========================================
# VENTANA PRINCIPAL
# ==========================================

def ventana_principal(nombre_vendedor, codigo_vendedor, correo):
    ventana = tk.Tk()
    ventana.title("SalasRefaction")
    ventana.geometry("1000x650")
    ventana.configure(bg="white")

    frame_superior = tk.Frame(ventana, bg="#f2f2f2", height=60)
    frame_superior.pack(fill="x", side="top")

    tk.Label(frame_superior, text="SR", font=("Arial Black", 18), bg="gray", fg="white",
             width=3, height=1).place(x=10, y=7)
    tk.Label(frame_superior, text="SalasRefaction",
             font=("Segoe UI Black", 20, "bold"), bg="#f2f2f2", fg="#1a1a1a").place(x=70, y=4)
    tk.Label(frame_superior,
             text=f"Vendedor: {nombre_vendedor} (ID: {codigo_vendedor})",
             font=("Segoe UI", 10), bg="#f2f2f2", fg="#444").place(x=75, y=38)

    frame_central = tk.Frame(ventana, bg="white")
    frame_central.pack(fill="both", expand=True)

    frame_botones = tk.Frame(frame_superior, bg="#f2f2f2")
    frame_botones.place(x=300, y=10)

    ttk.Button(frame_botones, text="Inicio",
               command=lambda: mostrar_inicio(frame_central, nombre_vendedor, codigo_vendedor, correo)
               ).grid(row=0, column=0, padx=5)

    ttk.Button(frame_botones, text="Pedidos",
               command=lambda: mostrar_historial_pedidos(frame_central)
               ).grid(row=0, column=1, padx=5)

    ttk.Button(frame_botones, text="Inventario",
               command=lambda: mostrar_inventario(frame_central)
               ).grid(row=0, column=2, padx=5)

    ttk.Button(frame_botones, text="Modificar Precios",
               command=lambda: modificar_precios(frame_central)
               ).grid(row=0, column=3, padx=5)

    ttk.Button(frame_botones, text="Agregar Producto",
               command=lambda: agregar_productos(frame_central)
               ).grid(row=0, column=4, padx=5)

    ttk.Button(frame_botones, text="Descuentos",
               command=lambda: aplicar_descuento_simple(frame_central)
               ).grid(row=0, column=5, padx=5)

    ttk.Button(frame_botones, text="Ventas",
               command=lambda: mostrar_historial_ventas(frame_central)
               ).grid(row=0, column=6, padx=5)

    tk.Frame(ventana, bg="black", height=2).pack(fill="x", side="bottom")

    mostrar_inicio(frame_central, nombre_vendedor, codigo_vendedor, correo)

    ventana.mainloop()


# ==========================================
# EJECUTAR PROGRAMA
# ==========================================

iniciar_sesion()

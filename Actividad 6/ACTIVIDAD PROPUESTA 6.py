import tkinter as tk 

# Debes escribir un usuario y contraseña
USUARIO = "Pamela_Olivo"
PASSWORD = "09011960"

# Funciones
def capturar_credenciales():
  usuario = input_usuario.get()
  password = input_password.get()

  if usuario == USUARIO and password == PASSWORD: 
    mensaje.config(text="Acceso correcto", foreground="green")
  else:
    mensaje.config(text="Usuario o contraseña incorrectos", foreground="red") 
  
  # Agregamos padx y pady también aquí para que mantenga el estilo
  mensaje.grid(row=4, column=0, padx=10, pady=10)

# Ventana principal
ventana = tk.Tk()
ventana.geometry("500x500")
ventana.title("Mi primera app con Tkinter")

# TRUCO PARA CENTRAR: Hacemos que la columna 0 ocupe todo el ancho disponible
ventana.columnconfigure(0, weight=1)


icon = tk.PhotoImage(file="pudin.png")
ventana.iconphoto(True, icon)


etiqueta_usuario = tk.Label(ventana, text="Usuario", font=("Arial", 13))
etiqueta_usuario.grid(row=0, column=0, padx=10, pady=10)

input_usuario = tk.Entry(ventana)
input_usuario.grid(row=1, column=0, padx=10, pady=10)

etiqueta_password = tk.Label(ventana, text="Password", font=("Arial", 13))
etiqueta_password.grid(row=2, column=0, padx=10, pady=10)

input_password = tk.Entry(ventana)
input_password.grid(row=3, column=0, padx=10, pady=10)

mensaje = tk.Label(ventana)
# Aparecerá en row=4 cuando se llame la función

boton = tk.Button(ventana, text="Haz click aquí", command=capturar_credenciales)
boton.grid(row=5, column=0, padx=10, pady=10)

etiqueta_autor = tk.Label(ventana, text="Por: Olkys Pamela Olivo Garrido")
etiqueta_autor.grid(row=6, column=0, padx=10, pady=10)

etiqueta_matricula = tk.Label(ventana, text="Matricula: LR-2024-02080")
etiqueta_matricula.grid(row=7, column=0, padx=10, pady=10)

ventana.mainloop()
import tkinter as tk
from tkinter import scrolledtext, messagebox
from google import genai

# 1. Configuración de la Nueva API
# IMPORTANTE: Cambia tu API Key si sigue siendo la misma, ya que es pública ahora.
GOOGLE_API_KEY = "AIzaSyCpE4S_fk5jmBb0xEtjtxFV7IFw8ikhY8U" 
client = genai.Client(api_key=GOOGLE_API_KEY)

# MODELO CORREGIDO: "gemini-2.0-flash" o "gemini-1.5-flash"
MODEL_ID = "gemini-2.5-flash" 

def enviar_consulta():
    pregunta = entrada.get()
    if pregunta.strip():
        try:
            # 1. Mostrar lo que tú escribiste inmediatamente
            area_texto.insert(tk.END, f"Tú: {pregunta}\n")
            area_texto.see(tk.END)
            root.update_idletasks() # Esto fuerza a la ventana a mostrar tu texto YA
            
            # 2. Limpiar la entrada
            entrada.delete(0, tk.END)
            
            # 3. Generar respuesta
            response = client.models.generate_content(
                model=MODEL_ID, 
                contents=pregunta
            )
            
            # 4. Mostrar respuesta de la IA
            if response.text:
                area_texto.insert(tk.END, f"IA: {response.text}\n\n")
            else:
                area_texto.insert(tk.END, "IA: [Sin respuesta del modelo]\n\n")
            
            area_texto.see(tk.END)
            
        except Exception as e:
            error_msg = str(e)
            if "429" in error_msg:
                messagebox.showwarning("Límite excedido", "Has superado el límite de la cuota gratuita. Espera un minuto.")
            elif "404" in error_msg:
                messagebox.showerror("Error de Modelo", f"El modelo '{MODEL_ID}' no existe. Usa 'gemini-2.0-flash'.")
            else:
                messagebox.showerror("Error", f"Ocurrió algo inesperado: {e}")

# 2. Configuración de la Ventana
root = tk.Tk()
root.title("Chat con Gemini AI (Corregido)")

entrada = tk.Entry(root, width=50)
entrada.pack(padx=10, pady=10)
entrada.bind("<Return>", lambda event: enviar_consulta())

boton = tk.Button(root, text="Preguntar a la IA", command=enviar_consulta)
boton.pack(pady=5)

area_texto = scrolledtext.ScrolledText(root, width=60, height=20)
area_texto.pack(padx=10, pady=10)

# 3. Ejecución
root.mainloop()
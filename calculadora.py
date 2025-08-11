import tkinter as tk
from tkinter import messagebox
import math

class Calculadora:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora Moderna")
        self.root.geometry("400x600")
        self.root.resizable(False, False)
        self.root.configure(bg="#2c3e50")
        
        # Variables
        self.valor_actual = tk.StringVar()
        self.valor_actual.set("0")
        self.operacion_pendiente = None
        self.valor_anterior = 0
        self.nuevo_numero = True
        self.historial = []
        
        self.crear_interfaz()
        
    def crear_interfaz(self):
        # Frame principal
        main_frame = tk.Frame(self.root, bg="#2c3e50", padx=20, pady=20)
        main_frame.pack(expand=True, fill="both")
        
        # Display
        display_frame = tk.Frame(main_frame, bg="#34495e", relief="raised", bd=3)
        display_frame.pack(fill="x", pady=(0, 20))
        
        self.display = tk.Label(
            display_frame,
            textvariable=self.valor_actual,
            font=("Arial", 32, "bold"),
            bg="#34495e",
            fg="#ecf0f1",
            anchor="e",
            padx=20,
            pady=20
        )
        self.display.pack(fill="x")
        
        # Frame para botones
        botones_frame = tk.Frame(main_frame, bg="#2c3e50")
        botones_frame.pack(expand=True, fill="both")
        
        # Configurar grid
        for i in range(6):
            botones_frame.grid_rowconfigure(i, weight=1)
        for i in range(4):
            botones_frame.grid_columnconfigure(i, weight=1)
        
        # Crear botones manualmente para evitar problemas con lambda
        self.crear_botones(botones_frame)
    
    def crear_botones(self, frame):
        """Crea los botones de la calculadora"""
        
        # Primera fila
        tk.Button(frame, text="C", font=("Arial", 18, "bold"), bg="#e74c3c", fg="white",
                 relief="flat", bd=0, command=self.limpiar).grid(row=0, column=0, padx=2, pady=2, sticky="nsew")
        
        tk.Button(frame, text="±", font=("Arial", 18, "bold"), bg="#95a5a6", fg="white",
                 relief="flat", bd=0, command=self.cambiar_signo).grid(row=0, column=1, padx=2, pady=2, sticky="nsew")
        
        tk.Button(frame, text="%", font=("Arial", 18, "bold"), bg="#95a5a6", fg="white",
                 relief="flat", bd=0, command=self.porcentaje).grid(row=0, column=2, padx=2, pady=2, sticky="nsew")
        
        tk.Button(frame, text="÷", font=("Arial", 18, "bold"), bg="#f39c12", fg="white",
                 relief="flat", bd=0, command=lambda: self.operacion("÷")).grid(row=0, column=3, padx=2, pady=2, sticky="nsew")
        
        # Segunda fila
        tk.Button(frame, text="7", font=("Arial", 18, "bold"), bg="#34495e", fg="white",
                 relief="flat", bd=0, command=lambda: self.agregar_numero("7")).grid(row=1, column=0, padx=2, pady=2, sticky="nsew")
        
        tk.Button(frame, text="8", font=("Arial", 18, "bold"), bg="#34495e", fg="white",
                 relief="flat", bd=0, command=lambda: self.agregar_numero("8")).grid(row=1, column=1, padx=2, pady=2, sticky="nsew")
        
        tk.Button(frame, text="9", font=("Arial", 18, "bold"), bg="#34495e", fg="white",
                 relief="flat", bd=0, command=lambda: self.agregar_numero("9")).grid(row=1, column=2, padx=2, pady=2, sticky="nsew")
        
        tk.Button(frame, text="×", font=("Arial", 18, "bold"), bg="#f39c12", fg="white",
                 relief="flat", bd=0, command=lambda: self.operacion("×")).grid(row=1, column=3, padx=2, pady=2, sticky="nsew")
        
        # Tercera fila
        tk.Button(frame, text="4", font=("Arial", 18, "bold"), bg="#34495e", fg="white",
                 relief="flat", bd=0, command=lambda: self.agregar_numero("4")).grid(row=2, column=0, padx=2, pady=2, sticky="nsew")
        
        tk.Button(frame, text="5", font=("Arial", 18, "bold"), bg="#34495e", fg="white",
                 relief="flat", bd=0, command=lambda: self.agregar_numero("5")).grid(row=2, column=1, padx=2, pady=2, sticky="nsew")
        
        tk.Button(frame, text="6", font=("Arial", 18, "bold"), bg="#34495e", fg="white",
                 relief="flat", bd=0, command=lambda: self.agregar_numero("6")).grid(row=2, column=2, padx=2, pady=2, sticky="nsew")
        
        tk.Button(frame, text="-", font=("Arial", 18, "bold"), bg="#f39c12", fg="white",
                 relief="flat", bd=0, command=lambda: self.operacion("-")).grid(row=2, column=3, padx=2, pady=2, sticky="nsew")
        
        # Cuarta fila
        tk.Button(frame, text="1", font=("Arial", 18, "bold"), bg="#34495e", fg="white",
                 relief="flat", bd=0, command=lambda: self.agregar_numero("1")).grid(row=3, column=0, padx=2, pady=2, sticky="nsew")
        
        tk.Button(frame, text="2", font=("Arial", 18, "bold"), bg="#34495e", fg="white",
                 relief="flat", bd=0, command=lambda: self.agregar_numero("2")).grid(row=3, column=1, padx=2, pady=2, sticky="nsew")
        
        tk.Button(frame, text="3", font=("Arial", 18, "bold"), bg="#34495e", fg="white",
                 relief="flat", bd=0, command=lambda: self.agregar_numero("3")).grid(row=3, column=2, padx=2, pady=2, sticky="nsew")
        
        tk.Button(frame, text="+", font=("Arial", 18, "bold"), bg="#f39c12", fg="white",
                 relief="flat", bd=0, command=lambda: self.operacion("+")).grid(row=3, column=3, padx=2, pady=2, sticky="nsew")
        
        # Quinta fila
        tk.Button(frame, text="0", font=("Arial", 18, "bold"), bg="#34495e", fg="white",
                 relief="flat", bd=0, command=lambda: self.agregar_numero("0")).grid(row=4, column=0, columnspan=2, padx=2, pady=2, sticky="nsew")
        
        tk.Button(frame, text=".", font=("Arial", 18, "bold"), bg="#34495e", fg="white",
                 relief="flat", bd=0, command=self.agregar_punto).grid(row=4, column=2, padx=2, pady=2, sticky="nsew")
        
        tk.Button(frame, text="=", font=("Arial", 18, "bold"), bg="#27ae60", fg="white",
                 relief="flat", bd=0, command=self.calcular).grid(row=4, column=3, padx=2, pady=2, sticky="nsew")
        
        # Sexta fila
        tk.Button(frame, text="√", font=("Arial", 18, "bold"), bg="#9b59b6", fg="white",
                 relief="flat", bd=0, command=self.raiz_cuadrada).grid(row=5, column=0, padx=2, pady=2, sticky="nsew")
        
        tk.Button(frame, text="x²", font=("Arial", 18, "bold"), bg="#9b59b6", fg="white",
                 relief="flat", bd=0, command=self.cuadrado).grid(row=5, column=1, padx=2, pady=2, sticky="nsew")
        
        tk.Button(frame, text="1/x", font=("Arial", 18, "bold"), bg="#9b59b6", fg="white",
                 relief="flat", bd=0, command=self.inverso).grid(row=5, column=2, padx=2, pady=2, sticky="nsew")
        
        tk.Button(frame, text="⌫", font=("Arial", 18, "bold"), bg="#e67e22", fg="white",
                 relief="flat", bd=0, command=self.borrar_ultimo).grid(row=5, column=3, padx=2, pady=2, sticky="nsew")
    
    def ajustar_color(self, color, ajuste):
        """Ajusta el brillo de un color"""
        # Convertir color hex a RGB
        color = color.lstrip('#')
        r = int(color[0:2], 16)
        g = int(color[2:4], 16)
        b = int(color[4:6], 16)
        
        # Ajustar brillo
        r = max(0, min(255, r + ajuste))
        g = max(0, min(255, g + ajuste))
        b = max(0, min(255, b + ajuste))
        
        return f"#{r:02x}{g:02x}{b:02x}"
    
    def agregar_numero(self, numero):
        """Agrega un número al display"""
        try:
            # Verificar si hay un error en pantalla
            if self.valor_actual.get() == "Error":
                self.limpiar()
            
            if self.nuevo_numero:
                self.valor_actual.set(numero)
                self.nuevo_numero = False
            else:
                if self.valor_actual.get() == "0":
                    self.valor_actual.set(numero)
                else:
                    self.valor_actual.set(self.valor_actual.get() + numero)
        except Exception as e:
            self.mostrar_error(f"Error al agregar número: {e}")
    
    def agregar_punto(self):
        """Agrega un punto decimal"""
        try:
            # Verificar si hay un error en pantalla
            if self.valor_actual.get() == "Error":
                self.limpiar()
                
            if "." not in self.valor_actual.get():
                self.valor_actual.set(self.valor_actual.get() + ".")
                self.nuevo_numero = False
        except Exception as e:
            self.mostrar_error(f"Error al agregar punto: {e}")
    
    def limpiar(self):
        """Limpia el display y reinicia las variables"""
        try:
            self.valor_actual.set("0")
            self.operacion_pendiente = None
            self.valor_anterior = 0
            self.nuevo_numero = True
        except Exception as e:
            self.mostrar_error(f"Error al limpiar: {e}")
    
    def cambiar_signo(self):
        """Cambia el signo del número actual"""
        try:
            # Verificar si hay un error en pantalla
            if self.valor_actual.get() == "Error":
                return
                
            valor = float(self.valor_actual.get())
            self.valor_actual.set(str(-valor))
        except ValueError:
            self.mostrar_error("Valor inválido para cambiar signo")
        except Exception as e:
            self.mostrar_error(f"Error al cambiar signo: {e}")
    
    def porcentaje(self):
        """Convierte el número actual a porcentaje"""
        try:
            # Verificar si hay un error en pantalla
            if self.valor_actual.get() == "Error":
                return
                
            valor = float(self.valor_actual.get())
            resultado = valor / 100
            self.formatear_resultado(resultado)
        except ValueError:
            self.mostrar_error("Valor inválido para porcentaje")
        except Exception as e:
            self.mostrar_error(f"Error al calcular porcentaje: {e}")
    
    def operacion(self, op):
        """Establece la operación a realizar"""
        try:
            # Verificar si hay un error en pantalla
            if self.valor_actual.get() == "Error":
                return
                
            if self.operacion_pendiente and not self.nuevo_numero:
                self.calcular()
            
            self.valor_anterior = float(self.valor_actual.get())
            self.operacion_pendiente = op
            self.nuevo_numero = True
        except ValueError:
            self.mostrar_error("Valor inválido para operación")
        except Exception as e:
            self.mostrar_error(f"Error al establecer operación: {e}")
    
    def calcular(self):
        """Realiza el cálculo con la operación pendiente"""
        try:
            # Verificar si hay un error en pantalla
            if self.valor_actual.get() == "Error":
                return
                
            if self.operacion_pendiente:
                valor_actual = float(self.valor_actual.get())
                resultado = None  # Inicializar resultado
                
                if self.operacion_pendiente == "+":
                    resultado = self.valor_anterior + valor_actual
                elif self.operacion_pendiente == "-":
                    resultado = self.valor_anterior - valor_actual
                elif self.operacion_pendiente == "×":
                    resultado = self.valor_anterior * valor_actual
                elif self.operacion_pendiente == "÷":
                    if valor_actual != 0:
                        resultado = self.valor_anterior / valor_actual
                    else:
                        self.mostrar_error("No se puede dividir por cero")
                        return

                if resultado is not None:
                    # Guardar en historial
                    self.historial.append(f"{self.valor_anterior} {self.operacion_pendiente} {valor_actual} = {resultado}")
                    self.formatear_resultado(resultado)
                    self.operacion_pendiente = None
                    self.nuevo_numero = True
        except ValueError:
            self.mostrar_error("Valor inválido para cálculo")
        except Exception as e:
            self.mostrar_error(f"Error en cálculo: {e}")
    
    def formatear_resultado(self, resultado):
        """Formatea el resultado para mostrarlo en el display"""
        try:
            if resultado.is_integer():
                self.valor_actual.set(str(int(resultado)))
            else:
                # Limitar decimales para evitar números muy largos
                self.valor_actual.set(str(round(resultado, 8)).rstrip('0').rstrip('.'))
        except Exception as e:
            self.mostrar_error(f"Error al formatear resultado: {e}")
    
    def raiz_cuadrada(self):
        """Calcula la raíz cuadrada del número actual"""
        try:
            # Verificar si hay un error en pantalla
            if self.valor_actual.get() == "Error":
                return
                
            valor = float(self.valor_actual.get())
            if valor >= 0:
                resultado = math.sqrt(valor)
                self.formatear_resultado(resultado)
            else:
                self.mostrar_error("No se puede calcular raíz de número negativo")
        except ValueError:
            self.mostrar_error("Valor inválido para raíz cuadrada")
        except Exception as e:
            self.mostrar_error(f"Error al calcular raíz cuadrada: {e}")
    
    def cuadrado(self):
        """Calcula el cuadrado del número actual"""
        try:
            # Verificar si hay un error en pantalla
            if self.valor_actual.get() == "Error":
                return
                
            valor = float(self.valor_actual.get())
            resultado = valor ** 2
            self.formatear_resultado(resultado)
        except ValueError:
            self.mostrar_error("Valor inválido para cuadrado")
        except Exception as e:
            self.mostrar_error(f"Error al calcular cuadrado: {e}")
    
    def inverso(self):
        """Calcula el inverso del número actual"""
        try:
            # Verificar si hay un error en pantalla
            if self.valor_actual.get() == "Error":
                return
                
            valor = float(self.valor_actual.get())
            if valor != 0:
                resultado = 1 / valor
                self.formatear_resultado(resultado)
            else:
                self.mostrar_error("No se puede calcular inverso de cero")
        except ValueError:
            self.mostrar_error("Valor inválido para inverso")
        except Exception as e:
            self.mostrar_error(f"Error al calcular inverso: {e}")
    
    def borrar_ultimo(self):
        """Borra el último dígito ingresado"""
        try:
            # Verificar si hay un error en pantalla
            if self.valor_actual.get() == "Error":
                self.limpiar()
                return
                
            valor_actual = self.valor_actual.get()
            if len(valor_actual) > 1:
                self.valor_actual.set(valor_actual[:-1])
            else:
                self.valor_actual.set("0")
        except (ValueError, IndexError) as e:
            self.mostrar_error(f"Error al borrar: {e}")
    
    def mostrar_error(self, mensaje):
        """Muestra un mensaje de error"""
        messagebox.showerror("Error", mensaje)
        self.valor_actual.set("Error")
        self.nuevo_numero = True

def main():
    root = tk.Tk()
    app = Calculadora(root)
    root.mainloop()

if __name__ == "__main__":
    main()
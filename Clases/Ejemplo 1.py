#Objetivo: Implementar un sistema básico de gestión de personal utilizando una clase padre 
#y al menos dos clases hijas para aplicar los conceptos de herencia y sobrescritura de 
#métodos. 

class Empleado:
    def __init__(self, nombre, id, salario_base):
        self.nombre = nombre
        self.id = id
        self.salario_base = salario_base

    def calcular_pago(self):
        return self.salario_base

    def mostrar_informacion(self):
        print(f"Nombre: {self.nombre}, ID: {self.id}")

class EmpleadoPorComision(Empleado):
    def __init__(self, nombre, id, salario_base, ventas_realizadas):
        super().__init__(nombre, id, salario_base)
        self.ventas_realizadas = ventas_realizadas

    def calcular_pago(self):
        return self.salario_base + (10 / 100) * self.ventas_realizadas

class EmpleadoHorasExtras(Empleado):
    def __init__(self, nombre, id, salario_base, horas_extras, valor_hora):
        super().__init__(nombre, id, salario_base)
        self.horas_extras = horas_extras
        self.valor_hora = valor_hora

    def calcular_pago(self):
        return self.salario_base + (self.horas_extras * self.valor_hora)

# Prueba del sistema
empleado1 = EmpleadoPorComision("Maria", 456, 1000.0, 1000.0)
empleado2 = EmpleadoHorasExtras("Pedro", 789, 1000.0, 10, 100.0)

print("Empleado por Comisión")
empleado1.mostrar_informacion() 
print(f"Pago total: {empleado1.calcular_pago()}")

print("Empleado con Horas Extras")
empleado2.mostrar_informacion()
print(f"Pago total: {empleado2.calcular_pago()}")

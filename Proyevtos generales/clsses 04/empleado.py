from persona import Persona
class Empleado(Persona):
    def __init__(self, puesto, salario, nombre, edad):
        super().__init__(nombre, edad)
        self.puesto = puesto
        self.salario = salario
    def mostar_datos(self):
        return f'''
    nombre del empleado: {self.nombre}
    edad del empleado: {self.edad}
    puesto del empleado: {self.puesto}
    salario del empleado: {self.salario}'''

    
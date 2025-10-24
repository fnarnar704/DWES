# Ejercicio 54: Sistema de Gestión de Empleados

# En esta actividad se desarrollará un sistema simple de gestión de empleados de una empresa.
# Requisitos:

# 1. Crea una clase Empleado que contenga:
# 2. Atributo de clase salario_medio que sea una lista en la que al inicializar un nuevo objeto se añada ese salario en ella.
# 3. Atributos privados nombre, salario, dni.
# 4. El atributo dni debe ser único, no puede haber dos empleados con el mismo dni.
# 5. Métodos getters y setters para ambos atributos.
# 6. Un método de instancia detalles() que muestre la información del empleado.
# 7. Un método de clase calcular_salario_medio que muestre el salario medio de los empleados.
# 8. Un método destructor que muestre un mensaje al eliminar el objeto.
# 9. Crea una subclase Gerente que herede de la clase Empleado.
# 10. Esta clase debe tener un atributo adicional privado llamado departamento.
# 11. Sobrescribe el método detalles() para que también muestre el departamento del gerente.
# 12. Utiliza el método super() para acceder al constructor de la clase Empleado.
# 13. Agrega un método de instancia llamadodescuento_sueldo() que calcule un descuento del 10% al salario y devuelva el salario modificado.
# 14. Agrega un método estático impuesto() que acepte un salario y devuelva el impuesto (21% del salario).

class Empleado:

    salario_medio = []
    dnis_registrados = set()

    def __init__(self, nombre, salario, dni):
        self.__nombre = nombre
        self.__salario = salario
        Empleado.salario_medio.append(self.salario)
        if dni in Empleado.dnis_registrados:
            raise ValueError("Ese DNI ya existe")
        Empleado.dnis_registrados.add(dni)
        self.__dni = dni

    @property
    def nombre(self):
        return self.__nombre
    
    @nombre.setter
    def nombre(self, valor):
        if isinstance(valor, str):
            self.__nombre = valor
        else:
            raise ValueError("El nombre debe ser una cadena de caracteres")
        
    @property
    def salario(self):
        return self.__salario
    
    @salario.setter
    def salario(self, valor):
        if isinstance(valor, float):
            self.__salario = valor
        else:
            raise ValueError("El salario debe ser un valor numérico")
        
    @property
    def dni(self):
        return self.__dni
    
    @dni.setter
    def dni(self, valor):
        if isinstance(valor, str) and len(valor) == 9:
            self.__dni = valor
        else:
            raise ValueError("El dni debe ser una cadena alfanumérica de 9 caracteres de longitud")
        
    def detalles(self):
        print(f"\nNombre del empleado: {self.nombre}")
        print(f"DNI: {self.dni}")
        print(f"Salario: {self.salario}€")

    @classmethod
    def calcular_salario_medio(cls):
        sumatorio = 0
        for salario in cls.salario_medio:
            sumatorio += salario
        return round(sumatorio / len(cls.salario_medio), 2)

    def __del__(self):
        print(f"El empleado {self.nombre} con DNI: {self.dni} ha sido eliminado correctamente.")


class Gerente(Empleado):

    @staticmethod
    def impuesto(valor):
        return valor * 0.21

    def __init__(self, nombre, salario, dni, departamento):
        super().__init__(nombre, salario, dni)
        self.__departamento = departamento

    @property
    def departamento(self):
        return self.__departamento
    
    @departamento.setter
    def departamento(self, valor):
        if isinstance(valor, str):
            self.__departamento = valor
        else:
            raise ValueError("El departamento debe ser una cadena de caracteres")

    def detalles(self):
        super().detalles()
        print(f"Departamento: {self.departamento}")

    def llamadodescuento_sueldo(self):
        return self.salario * 0.9



empleado1 = Gerente("Curro", 2682.56, "32922704K", "Software")
empleado2 = Empleado("Rubén", 1232.16, "34543281H")
print(Empleado.calcular_salario_medio())
empleado1.llamadodescuento_sueldo()
print(Gerente.impuesto(2500))

empleado1.detalles()

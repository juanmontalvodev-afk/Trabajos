from datetime import datetime, timedelta

class Membresia:
    def _init_(self,tipo,duracion_dias):
        self.tipo = tipo
        self.duracion_dias = duracion_dias
        self.fecha_inicio = datetime.now()
        self.fecha_fin = self.fecha_inicio + timedelta(days=duracion_dias) 


    def esta_activa(self):
        return datetime.now() <= self.fecha_fin 
    

class pago:
    def _init_(self,monto,metodo):
        self.monto = monto
        self.metodo = metodo
        self.fecha = datetime.now()

class cliente:
    def _init_(self,nombre,id_cliente):
        self.nombre = nombre
        self.id_cliente = id_cliente
        self.membresia = None
        self.pagos = []

    def asignar_membresia(self, membresia):
        self.membresia = membresia 

    def registrar_gastos(self, pago):
        self.pagos.append(pago)


class Gimmnasio:
    def __init__(self):
        self.clientes = []

    def registrar_cliente(self,cliente):
        self.clientes.append(cliente)

    def buscar_cliente(self, id_cliente):
        for c in self.clientes:
            if c.id_cliente == id_cliente:
                return c 
        return None 
    
    def reporte_diario(self):
        print("reporte diario")
        for c in self.clientes:
            estado = "Activo" if c.membresia and c.membresia.esta_activa()else "Inactive"
            print(f"Clientes: {c.nombre} | Membresia {estado} | pagos: {len(c.pagos)}")


def main():
    gimnasio = Gimmnasio()

    while True:
        print("sistema gimnasio")
        print("1. Registrar cliente")
        print("2. asignar membresia")
        print("3. Registrar pago")
        print("4. verq reporte diario")
        print("5. salir")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            nombre = input("Ingrese el nombre del cliente: ")
            id_cliente = int(input("ID: "))
            cliente = cliente(nombre, id_cliente)
            gimnasio.registrar_cliente(cliente)
            print("Cliente registrado exitosamente")

        elif opcion == "2":
            id_cliente = int(input("ID del cliente: "))
            cliente = gimnasio.buscar_cliente(id_cliente)
            if cliente:
                tipo = input("Tipo de membresia (mensual/anual): ")
                duracion_dias = 30 if tipo == "mensual" else 365
                membresia = Membresia(tipo, duracion_dias)
                cliente.asignar_membresia(membresia)
                print("Membresia asignada")
            else:
                print("Cliente no encontrado")

        elif opcion == "3":
            id_cliente = int(input("ID del cliente: "))
            cliente = gimnasio.buscar_cliente(id_cliente)
            if cliente:
                monto = float(input("Monto del pago: "))
                metodo = input("Metodo de pago: ")
                pago = pago(monto, metodo)
                cliente.registrar_gastos(pago)
                print("Pago registrado")
            else:
                print("Cliente no encontrado")

        elif opcion == "4":
            gimnasio.reporte_diario()

        elif opcion == "5":
            print("Saliendo del sistema...")
            break

        else:
            print("Opcion no valida. Por favor, seleccione una opcion valida.")


if __name__ == "__main__":    
    main()
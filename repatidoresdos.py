class Repartidor:
    def __init__(self, nombre, paquetes, zona):
        if not nombre or not zona or paquetes < 0:
            raise ValueError("Datos inválidos.")
        self.nombre = nombre
        self.paquetes = paquetes
        self.zona = zona

    def __str__(self):
        return f"{self.nombre} - {self.paquetes} paquetes - Zona: {self.zona}"


class EmpresaMensajeria:
    def __init__(self):
        self.repartidores = []

    def agregar_repartidor(self, repartidor):
        for r in self.repartidores:
            if r.nombre.lower() == repartidor.nombre.lower():
                print(f"Repartidor '{repartidor.nombre}' ya existe.")
                return False
        self.repartidores.append(repartidor)
        return True

    def ordenar_por_paquetes(self):
        def quicksort(lista):
            if len(lista) <= 1:
                return lista
            pivote = lista[0]
            mayores = [r for r in lista[1:] if r.paquetes > pivote.paquetes]
            iguales = [r for r in lista[1:] if r.paquetes == pivote.paquetes]
            menores = [r for r in lista[1:] if r.paquetes < pivote.paquetes]
            return quicksort(mayores) + [pivote] + iguales + quicksort(menores)

        self.repartidores = quicksort(self.repartidores)

    def buscar_repartidor(self, nombre):
        for r in self.repartidores:
            if r.nombre.lower() == nombre.lower():
                return r
        return None

    def mostrar_ranking(self):
        print("\n Ranking ")
        for r in self.repartidores:
            print(r)

    def estadisticas(self):
        if not self.repartidores:
            print("No hay repartidores registrados.")
            return

        total = sum(r.paquetes for r in self.repartidores)
        promedio = total / len(self.repartidores)
        max_paquetes = max(r.paquetes for r in self.repartidores)
        min_paquetes = min(r.paquetes for r in self.repartidores)

        top = [r.nombre for r in self.repartidores if r.paquetes == max_paquetes]
        bottom = [r.nombre for r in self.repartidores if r.paquetes == min_paquetes]

        print("\n Estadísticas ")
        print(f"Total de paquetes: {total}")
        print(f"Promedio de paquetes: {promedio:.2f}")
        print(f"Mayor número de entregas: {', '.join(top)} ({max_paquetes})")
        print(f"Menor número de entregas: {', '.join(bottom)} ({min_paquetes})")

def main():
    empresa = EmpresaMensajeria()
    try:
        cantidad = int(input("Cantidad de repartidores: "))
    except ValueError:
        print("⚠️ Ingrese un número válido.")
        return

    for i in range(1, cantidad + 1):
        print(f"\nIngrese datos del repartidor {i}:")
        nombre = input("Nombre: ").strip()
        try:
            paquetes = int(input("Paquetes: "))
        except ValueError:
            print("Paquetes debe ser un número entero.")
            continue
        zona = input("Zona: ").strip()

        try:
            repartidor = Repartidor(nombre, paquetes, zona)
            empresa.agregar_repartidor(repartidor)
        except ValueError as e:
            print(f" Error: {e}")

    print("\nLista original ")
    for r in empresa.repartidores:
        print(r)

    empresa.ordenar_por_paquetes()
    empresa.mostrar_ranking()

    nombre_busqueda = input("\nBuscar repartidor: ")
    encontrado = empresa.buscar_repartidor(nombre_busqueda)
    if encontrado:
        print(encontrado)
    else:
        print(f"Repartidor '{nombre_busqueda}' no encontrado.")

    empresa.estadisticas()

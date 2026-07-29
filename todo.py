import csv


CSV_FILE = "todos.csv"


def cargar_tareas(archivo):
	tareas = []
	try:
		with open(archivo, mode="r", newline="", encoding="utf-8") as f:
			lector = csv.reader(f)
			for fila in lector:
				if fila:
					tareas.append(fila[0])
	except FileNotFoundError:
		print(f"No existe '{archivo}'. Se iniciara una lista vacia.")
	return tareas


def guardar_tareas(archivo, tareas):
	with open(archivo, mode="w", newline="", encoding="utf-8") as f:
		escritor = csv.writer(f)
		for tarea in tareas:
			escritor.writerow([tarea])
	print(f"Tareas guardadas en '{archivo}'.")


def listar_tareas(tareas):
	if not tareas:
		print("No hay tareas registradas.")
		return

	print("\nLista de tareas:")
	for i, tarea in enumerate(tareas, start=1):
		print(f"{i}. {tarea}")


def crear_tarea(tareas):
	descripcion = input("Escribe la nueva tarea: ").strip()
	if not descripcion:
		print("La tarea no puede estar vacia.")
		return
	tareas.append(descripcion)
	print("Tarea creada.")


def borrar_tarea(tareas):
	if not tareas:
		print("No hay tareas para borrar.")
		return

	listar_tareas(tareas)
	opcion = input("Numero de tarea a borrar: ").strip()

	if not opcion.isdigit():
		print("Debes ingresar un numero valido.")
		return

	indice = int(opcion) - 1
	if indice < 0 or indice >= len(tareas):
		print("Numero fuera de rango.")
		return

	eliminada = tareas.pop(indice)
	print(f"Tarea eliminada: {eliminada}")


def mostrar_menu():
	print("\n=== ADMINISTRADOR DE TAREAS ===")
	print("1. Crear tarea")
	print("2. Borrar tarea")
	print("3. Listar tareas")
	print("4. Cargar tareas desde CSV")
	print("5. Guardar tareas en CSV")
	print("6. Salir")


def main():
	tareas = []

	while True:
		mostrar_menu()
		opcion = input("Selecciona una opcion: ").strip()

		if opcion == "1":
			crear_tarea(tareas)
		elif opcion == "2":
			borrar_tarea(tareas)
		elif opcion == "3":
			listar_tareas(tareas)
		elif opcion == "4":
			tareas = cargar_tareas(CSV_FILE)
			print("Tareas cargadas.")
		elif opcion == "5":
			guardar_tareas(CSV_FILE, tareas)
		elif opcion == "6":
			print("Saliendo del programa...")
			break
		else:
			print("Opcion no valida. Intenta de nuevo.")


if __name__ == "__main__":
	main()

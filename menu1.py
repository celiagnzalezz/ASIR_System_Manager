#Importar módulo de información del sistema y gestión básica
import os

#Funciones
def info_sistema():
	try:
		info = os.uname()
		print(f"Nombre del equipo: {info.nodename}")
		print(f"Sistema operativo: {info.sysname} ({os.name})")
		print(f"CPU lógicas: {os.cpu_count()}")
	except AttributeError:
		print(f"Tipo de SO: {os.name}")
		print(f"CPU lógicas: {os.cpu_count()}")


def dir_actual():
	#Mostrar directorio actual
	print(f"Directorio actual: {os.getcwd()}")


def listar_laboratorio():
	ruta_lab = "laboratorio"
	#Comprobar si la carpeta no existe
	if not os.path.exists(ruta_lab):
		print("La carpeta no existe.")
		return

	#Listar elementos del directorio
	elementos = sorted(os.listdir(ruta_lab))
	print(f"Contenido de {ruta_lab}:")
	if not elementos:
		print("Carpeta vacía, nada que mostrar.")
	else:
		#Bucle para cada elemento
		for elemento in elementos:
			ruta_elemento = os.path.join(ruta_lab, elemento)
			if os.path.isdir(ruta_elemento):
				tipo = "Directorio"
			else:
				tipo = "Archivo"
			print(f"[{tipo}] - {elemento}")


def crear_dir_prueba():
	#Comprobar que existe la ruta
	ruta_salidas = os.path.join("laboratorio", "salidas")
	#Crear la carpeta de prueba si no está ya creada
	os.makedirs(ruta_salidas, exist_ok=True)

	ruta_prueba = os.path.join("ruta_salidas", "carpeta_prueba1")
	if os.path.exists(ruta_prueba):
		print(f"El directorio {ruta_prueba} ya existe.")
		return

	try:
		#Crear carpeta de prueba
		osmkdir(ruta_prueba)
		print(f"El directorio {ruta_prueba} ha sido creado correctamente.")
	#Control de errores
	except OSError:
		print(f"Error al crear el directorio {ruta_prueba}: {OSError}")


def mostrar_menu():
	while True:
		print("\n=========================")
		print("Información del sistema")
		print("=============================")
		print("1. Nombre del equipo, SO y CPU lógicas")
		print("2. Directorio de trabajo actual")
		print("3. Listar contenido de laboratorio")
		print("4. Crear directorio de prueba en laboratorio/salidas")
		print("0. Volver al menú principal")
		opcion = input("Seleccione una opción: ").strip()

		if opcion == "1":
			info_sistema()
		elif opcion == "2":
			dir_actual()
		elif opcion == "3":
			listar_laboratorio()
		elif opcion == "4":
			crear_dir_prueba()
		elif opcion == "0":
			print("Saliendo de menú 1......")
			break
		else:
			print("Opción no válida. Introduzca un número del 0 al 4.")

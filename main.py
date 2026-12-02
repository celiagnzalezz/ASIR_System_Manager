#Importar submenús
import menu1
#import menu2
#import menu3

def mostrar_menu_principal():
	#Bucle para mantener el menú activo
	while True:
		print("\n===========================")
		print("ASIR SYSTEM MANAGER v0.1")
		print("============================")
		print("1. Información del sistema")
		print("2. Gestión de archivos y copias")
		print("3. Monitorización del equipo")
		print("0. Salir")
		opcion = input("Seleccione una opcion: ").strip()

		#Abrir submenus correspondientes
		if opcion == "1":
			menu1.mostrar_menu()
		elif opcion == "2":
			menu2.mostrar_menu()
		elif opcion == "3":
			menu3.mostrar_menu()
		elif opcion == "0":
			print("Saliendo del programa.....")
			break
		else:
			print("Opción no válida. Introduce un número del 0 al  3")

#Evitar que el menú arranque si otro archivo importara main.py
if __name__ == "__main__":
	mostrar_menu_principal()

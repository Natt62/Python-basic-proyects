
import os 
def limpiar_pantalla():
    if os.name == "nt":
        os.system("cls")

print("¡Bienvenido a la calculadora de calificaciones!")  

calificaciones = []

while True: 

    print("\n******************************************************")
    print("*           1. Agregar calificaciones                *")
    print("*             2. Calcular promedio                   *")
    print("*   3. Verificar si el estudiante ha aprobado o no   *")
    print("*       4. Mostrar todas las calificaciones          *")
    print("*     5. Modificar o eliminar una calificación       *")
    print("*          6. Estadísticas adicionales               *")
    print("*                   7. Salir                         *")
    print("******************************************************\n")
    
    try: 
        opcion = float(input("\nIngrese la opción que desea realizar: "))
    except:
        print("Ingresó una opción no valida")
    try:
        if opcion == 1: 
            limpiar_pantalla()
            try:
                calificacion = float(input("Ingrese una calificación (999 para terminar): "))
                while calificacion != 999:
                    calificaciones.append(calificacion)
                    calificacion = float(input("Ingrese una calificación (999 para terminar): "))
            except: 
                limpiar_pantalla()
                print("\n ",calificaciones)

        elif opcion == 2: 
            limpiar_pantalla()
            sumatoria = 0 
            try: 
                for i in calificaciones: 
                    sumatoria += i 
                promedio = sumatoria / len(calificaciones)
                limpiar_pantalla()
                print("\nEl promedio del estudiante es: ", round(promedio, 2), "\n")
            except: 
                limpiar_pantalla()
                print("No hay ninguna calificación registrada\n")

        elif opcion == 3: 
            limpiar_pantalla()
            try: 
                if promedio >= 70: 
                    limpiar_pantalla()
                    print("\nEl estudiante ha aprobado, ¡Felicidades!")
                else: 
                    limpiar_pantalla()
                    print("\nEl estudiante ha reprobado\n") 
            except: 
                print("No hay ninguna calificación registrada\n")

        elif opcion == 4: 
            limpiar_pantalla()
            print("Las calificaciones son: ", calificaciones) 
            
        elif opcion == 5: 
            limpiar_pantalla()
            try: 
                print(calificaciones)
                elemento_elegido = float(input("Ingrese la calificación que desea modificar o eliminar: "))
                if elemento_elegido in calificaciones:
                    modificar_eliminar = float(input("Ingrese la opción que desea realizar \n1. Modificar calificación \n2. Eliminar calificación \nOpción: "))
                    indice = calificaciones.index(elemento_elegido)
                    if modificar_eliminar == 1:
                        nueva_calificacion = float(input("Ingrese la nueva calificación: "))
                        calificaciones[indice] = nueva_calificacion
                        limpiar_pantalla()
                        print("Calificación modificada con éxito.\n")
                    elif modificar_eliminar == 2:  
                        del calificaciones[indice]
                        limpiar_pantalla()
                        print("Calificación eliminada con éxito.\n")
                    else:
                        print("\nHa elegido una opción no válida.\n")
                else:
                    print("La calificación no se encuentra en la lista.\n")
            except: 
                print("No hay ninguna calificación registrada o ingresó una opción no válida\n")

        elif opcion == 6: 
            limpiar_pantalla()
            try: 
                calificaciones.sort() 
                print("\nLa calificacion más baja fue: ", calificaciones[0])
                print("\nLa calificacion más alta fue: ", calificaciones[-1], "\n") 
            except: 
                print("No hay ninguna calificación registrada\n")
        
        elif opcion == 7: 
            limpiar_pantalla()
            print("\n¡Gracias por usar la calculadora de calificaciones!")
            break

        else: 
            limpiar_pantalla()
            print("Ha ingresado una opción no válida ")
    except:
        None

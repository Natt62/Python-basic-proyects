
print("Este programa le permitirá averiguar el área de una de las siguientes figuras geométricas \n") 
print("Seleccione el número (NO nombre) de la figura geomética de la que desea conocer el área: ")                                                    # estas líneas muestran la funcionalidad del programa 
figura = int(input("1) Cículo \n2) Cuadrado \n3) Rectángulo \n4) Triángulo \n5) Trapecio \n6) Rombo \n7) Péntágono regular \nNúmero de figura:  "))   # esta línea permite que el usuario seleccione la figura 
         

if figura == 1:                                                               # si el usurio selecciona el 1, es decir, el círculo, el programa solicitará los datos para obtener el área del círculo 
    print("ha seleccionado el círculo")
    radio = float(input("Ingrese la medida del radio del círculo: "))         # el programa solicita el radio del círculo 
    if radio < 0:                                                             # si el radio ingresado es negativo, se imprime en pantalla que el número no es válido   
        print("Número no válido. Solo números positivos.") 
    else: 
        areaCir = 3.14 * radio**2                                             # si el número ingresado es válido, el programa prosigue con el cálculo del área e imprime el resultado 
        print("El área del círculo es: ", areaCir)    
    print("a continuación, calcularemos el perímetro del círculo, utilizando el mismo radio que ingresó")  # ahora el código calcula el perímetro utilizando el mismo radio que el usuario ingresó antes
    perimetroC = 2 * 3.14 * radio                            # no se solicita de nuevo el radio, ya que es el mismo ya ingreado por el usuario
    print("El perímetro del circulo es: ", perimetroC)       # se imprime el resultado del perímetro 


elif figura == 2: 
    print("ha seleccionado el cuadrado")                                  # este bloque (líneas 20-27) calcula el área de un cuadrado. 
    lado = float(input("Ingrese la medida de un lado del cuadrado: "))    # se solicita la medida de un lado 
    if lado < 0: 
        print("Número no válido. Solo números positivos.")                # si el número ingresado es negativo, se imprime en pantalla que el número no es válido 
    else: 
        areaCu = lado**2
        print("El área del cuadrado es: ", areaCu)                         # se realiza el cálculo y se imprime en pantalla 


elif figura == 3: 
    print("ha seleccionado el rectángulo") 
    base = float(input("Ingrese la medida de la base: "))     
    if base < 0: 
        print("Número no válido. Solo números positivos.")    
    else: 
        altura = float(input("Ingrese la medida de la altura: "))    # si la base o la altura son negativas, el programa no admite los números
        if altura < 0: 
            print("Número no válido. Solo números positivos.")  
        else: 
            areaRec = base * altura
            print("El área del rectángulo es: ", areaRec) 
# este bloque (líneas 30-41) calcula el área de un rectángulo, solicita base y altura y luego imprime el resultado en pantalla. 

elif figura == 4: 
    print("ha seleccionado el triángulo") 
    base = float(input("Ingrese la medida de la base: "))
    if base < 0:                                                                       
        print("Número no válido. Solo números positivos.")            # si la base o la altura son negativas, el programa no admite los números
    else: 
        altura = float(input("Ingrese la medida de la altura: ")) 
        if altura < 0: 
            print("Número no válido. Solo números positivos.") 
        else: 
            areaTri = (base * altura)/2
            print("El área del triángulo es: ", areaTri)
    print("A continuación calcularemos el perímetro del triángulo") 
    lado1 = float(input("ingrese la medida del lado 1 del triángulo: ")) 
    if lado1 < 0: 
        print("Número no válido. Solo números positivos.") 
    else: 
        lado2 = float(input("ingrese la medida del lado 2 del triángulo: "))                  # no se admite que lado1, lado2 o lado3 sean negativos, de lo contrario el programa no continúa 
        if lado2 < 0: 
            print("Número no válido. Solo números positivos.") 
        else: 
            lado3 = float(input("ingrese la medida del lado 3 del triángulo: ")) 
            perimetroTri = lado1 + lado2 + lado3 
            print("El perímetro del triángulo es: ", perimetroTri) 
# este bloque (líneas 44-67) calcula el área de un triángulo, solicita base y altura y luego imprime el resultado en pantalla. 
# además, luego de calcular el área, solicita la medida de los tres lados del triángulo para poder calcular el perímetro, no se admiten números negativos. 


elif figura == 5: 
    print("ha seleccionado el trapecio") 
    base_mayor = float(input("Ingrese la medida de la base mayor: "))
    if base_mayor < 0: 
        print("Número no válido. Solo números positivos.") 
    else: 
        base_menor = float(input("Ingrese la medida de la base menor: "))  # no se aceptan datos negativos, entonces si la base mayor, menor o la altura son negativas el programa no continúa. 
        if base_menor < 0: 
            print("Número no válido. Solo números positivos.") 
        else: 
            altura = float(input("Ingrese la medida de la altura: ")) 
            if altura < 0: 
                print("Número no válido. Solo números positivos.")
            else:  
                areaTra = ((base_mayor + base_menor) * altura)/2 
                print("El área del trapecio es: ", areaTra)
# este bloque (líneas 72-87) calcula el área de un trapecio, solicita base mayor y menor y altura y luego imprime el resultado en pantalla. 


elif figura == 6: 
    print("ha seleccionado el rombo") 
    diag_mayor = float(input("Ingrese la medida de la diagonal mayor: "))     # la diagonal mayor y menor ingresadas deben ser postivas para que el programa pueda calcular el área. 
    if diag_mayor < 0: 
        print("Número no válido. Solo números positivos.")
    else:  
        diag_menor = float(input("Ingrese la medida de la diagonal menor: "))
        if diag_menor < 0: 
            print("Número no válido. Solo números positivos.") 
        else:   
            areaRom = (diag_mayor * diag_menor)/2 
            print("El área del rombo es: ", areaRom) 
    print("A continuación calcularemos el perímetro")
    ladoRom = float(input("Ingrese la medida de un lado: "))
    if ladoRom < 0: 
        print("Número no válido. Solo números positivos.")                 # el programa permite calcular el perímetro del rombo, solicitando la medida de un lado. 
    else: 
        perimetroRom = ladoRom * 4 
        print("la medida del perímetro del rombo es: ", perimetroRom)
# este bloque (líneas 91-109) calcula el área y el perímetro de un rombo, solo admite números positivos y luego imprime el resultado en pantalla. 


elif figura == 7: 
    print("ha seleccionado el pentágono regular") 
    perimetro = float(input("Ingrese la medida del perímetro: "))         # se solicita el perimetro y la apotema, ambas deben ser positivas para que el programa funcione. 
    if perimetro < 0: 
        print("Número no válido. Solo números positivos.")
    else:  
        apotema = float(input("Ingrese la medida de la apotema: "))  
        if apotema < 0: 
            print("Número no válido. Solo números positivos.") 
        else: 
            areaPen = (perimetro * apotema)/2 
            print("El área del pentágono es: ", areaPen) 
# este bloque (líneas 113-124) calcula el área de un pentágono regular, solo admite números positivos y luego imprime el resultado en pantalla. 

else: 
    print("El número que ingresó no es válido o ingresó letras/palabras. \nInténtelo de nuevo") 
# si el número ingresado por el usuario no está entre el 1-7, el programa no procesará nada e imprimirá que el número no es válido. 
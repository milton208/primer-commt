#1. Clasificación de edad

#edad = int(input("Ingresá tu edad: "))
#if edad < 18:
 #   print("Sos menor de edad")
#elif edad >= 18 and edad <= 64:
 #   print("Sos adulto")
#else:
 #   print("Sos adulto mayor")
 
 #2. Verificación de velocidad
#velocidad = int(input("Ingresá la velocidad del vehículo: "))
#if velocidad <= 60:
    #print("Vas dentro del límite permitido")
#elif velocidad >= 61 and velocidad <= 80:
  #  print("Tenés exceso leve")
#else:
 #   print("Tenés exceso grave, bajá un cambio ")#
 
 #3. Menú de restaurante
#print("Menú:")
#print("1. Hamburguesa")
#print("2. Pizza")
#print("3. Ensalada")
#print("4. Salir")
#opcion = int(input("Elegí una opción: "))
#match opcion:
#    case 1:
#        print("Elegiste Hamburguesa ")
#    case 2:
#        print("Elegiste Pizza ")
#    case 3:
#        print("Elegiste Ensalada ")
#    case 4:
#        print("Saliendo del programa...")
#    case _:
#        print("Opción inválida")

#4. Cajero automático
#saldo = float(input("Ingresá tu saldo: "))
#retiro = float(input("Ingresá el monto a retirar: "))
#if retiro <= saldo:
#    saldo -= retiro
#    print("Retiro exitoso")
#    print("Saldo restante:", saldo)
#else:
#    print("Fondos insuficientes")

#5. Día laboral o finde
dia = int(input("Ingresá un número del 1 al 7: "))
if dia >= 1 and dia <= 5:
    print("Es un día laboral")
elif dia == 6 or dia == 7:
    print("Es fin de semana ")
else:
    print("Número inválido")
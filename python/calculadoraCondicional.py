print("================================================================")
print("======================MI=CALCULADORA=XD=:)======================")
print("================================================================")

while True:
    print("")
    print("¿Qué operación vamos a hacer?")
    print("1)sumar")
    print("2)restar")
    print("3)multiplicar")
    print("4)dividir")
    print("5)salir")
    print("")

    opcion = input("Elige una opción: ")
    if opcion == "1":
        num1 = input("ingresa el primer número:")
        num1 = int(num1)
        num2 = input("ingresa el segundo número:")
        num2 = int(num2)
        print("el resultado de la suma es:", num1+num2)
    elif opcion == "2":
        num1 = input("ingresa el primer número:")
        num1 = int(num1)
        num2 = input("ingresa el segundo número:")
        num2 = int(num2)
        print("el resultado de la resta es:", num1-num2)
    elif opcion == "3":
        num1 = input("ingresa el primer número:")
        num1 = int(num1)
        num2 = input(" ingresa el se gundo número:")
        num2 = int(num2)
        print("el resultado de la multiplicación es:", num1*num2)
    elif opcion == "4":
        num1 = input("ingresa el primer número:")
        num1 = int(num1)
        num2 = input("ingresa el segundo número:")
        num2 = int(num2)
        print("el resultado de la división es:", num1/num2)
    elif opcion == "5":
        print("gracias por usar la calculadora")
        break

    else:
        print("te equivocastes,intentalo de nuevo")

    print("==================================")
    print("===========HASTA=PRONTO===========")
    print("==================================")
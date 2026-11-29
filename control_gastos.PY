# GastoFácil - Control de Gastos Personales
# Autor: [SARA VILLACIS ]

gastos = []
categorias = ["Comida", "Transporte", "Estudios", "Entretenimiento", "Salud", "Otros"]

def registrar_gasto():
    print("\n--- Registrar gasto ---")
    descripcion = input("Descripción: ").strip()
    while descripcion == "":
        print("La descripción no puede estar vacía.")
        descripcion = input("Descripción: ").strip()
    for i, categoria in enumerate(categorias, start=1):
        print(f"{i}. {categoria}")
    opcion = input("Categoría (número): ")
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > len(categorias):
        print("Selección inválida.")
        opcion = input("Categoría (número): ")
    categoria = categorias[int(opcion)-1]
    valor = input("Valor ($): ")
    while True:
        try:
            valor = float(valor)
            if valor > 0:
                break
            print("El valor debe ser mayor que cero.")
        except ValueError:
            print("Ingrese un número válido.")
        valor = input("Valor ($): ")
    gastos.append({"descripcion": descripcion, "categoria": categoria, "valor": valor})
    print("Gasto registrado correctamente.")

def mostrar_gastos():
    print("\n--- Gastos registrados ---")
    if len(gastos) == 0:
        print("No existen gastos registrados.")
    else:
        for i, gasto in enumerate(gastos, start=1):
            print(f"{i}. {gasto['descripcion']} | {gasto['categoria']} | ${gasto['valor']:.2f}")

def consultar_categoria():
    print("\n--- Consultar por categoría ---")
    for i, categoria in enumerate(categorias, start=1):
        print(f"{i}. {categoria}")
    opcion = input("Categoría (número): ")
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > len(categorias):
        print("Selección inválida.")
        opcion = input("Categoría (número): ")
    categoria = categorias[int(opcion)-1]
    total = 0
    encontrado = False
    for gasto in gastos:
        if gasto["categoria"] == categoria:
            print(f"{gasto['descripcion']} - ${gasto['valor']:.2f}")
            total += gasto["valor"]
            encontrado = True
    if encontrado:
        print(f"Total en {categoria}: ${total:.2f}")
    else:
        print("No hay gastos en esta categoría.")

def calcular_total():
    total = 0
    for gasto in gastos:
        total += gasto["valor"]
    print(f"Total de gastos: ${total:.2f}")

def gasto_mayor():
    if len(gastos) == 0:
        print("No hay gastos registrados.")
    else:
        mayor = gastos[0]
        for gasto in gastos:
            if gasto["valor"] > mayor["valor"]:
                mayor = gasto
        print(f"Gasto más alto: {mayor['descripcion']} - ${mayor['valor']:.2f}")

def menu():
    opcion = ""
    while opcion != "6":
        print("\n===== GASTOFÁCIL =====")
        print("1. Registrar gasto")
        print("2. Mostrar gastos")
        print("3. Consultar por categoría")
        print("4. Calcular total")
        print("5. Consultar gasto más alto")
        print("6. Salir")
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            registrar_gasto()
        elif opcion == "2":
            mostrar_gastos()
        elif opcion == "3":
            consultar_categoria()
        elif opcion == "4":
            calcular_total()
        elif opcion == "5":
            gasto_mayor()
        elif opcion == "6":
            print("Gracias por utilizar GastoFácil.")
        else:
            print("Opción incorrecta. Elija del 1 al 6.")

menu()

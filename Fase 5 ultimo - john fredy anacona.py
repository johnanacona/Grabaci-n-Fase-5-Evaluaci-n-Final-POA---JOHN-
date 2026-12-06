# -*- coding: utf-8 -*-
"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 1: Evaluación del nivel de compromiso de sesiones de clientes
"""

DURACION_ALTA = 180
CLICS_ALTOS = 8
DURACION_BAJA = 60
CLICS_BAJOS = 3

sesiones = [
    ["C001", 240, 12],
    ["C002", 45, 10],
    ["C003", 120, 5],
    ["C004", 300, 2],
    ["C005", 200, 8],
    ["C006", 181, 9],
    ["C007", 60, 3],
]


def clasificar_compromiso(duracion, clics):
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        return "Alto"
    elif duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        return "Bajo"
    else:
        return "Medio"


def mostrar_informe(matriz):
    print()
    print("=" * 58)
    print("      INFORME DE NIVEL DE COMPROMISO POR SESIÓN")
    print("=" * 58)
    print(f"{'N°':<4}{'ID Cliente':<12}{'Duración (s)':>13}{'Clics':>8}   {'Compromiso':<10}")
    print("-" * 58)

    contador = 1
    for fila in matriz:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{contador:<4}{id_cliente:<12}{duracion:>13}{clics:>8}   {nivel:<10}")
        contador += 1

    print("-" * 58)
    mostrar_resumen(matriz)


def mostrar_resumen(matriz):
    total_alto = 0
    total_medio = 0
    total_bajo = 0

    for fila in matriz:
        nivel = clasificar_compromiso(fila[1], fila[2])
        if nivel == "Alto":
            total_alto += 1
        elif nivel == "Medio":
            total_medio += 1
        else:
            total_bajo += 1

    print(f"Total de sesiones evaluadas: {len(matriz)}")
    print(f"  Compromiso Alto : {total_alto}")
    print(f"  Compromiso Medio: {total_medio}")
    print(f"  Compromiso Bajo : {total_bajo}")
    print("=" * 58)


def leer_entero(mensaje):
    while True:
        dato = input(mensaje).strip()
        if dato.isdigit():
            return int(dato)
        print("   Dato no válido. Escriba un número entero mayor o igual a 0.")


def id_existe(matriz, id_cliente):
    for fila in matriz:
        if fila[0] == id_cliente:
            return True
    return False


def agregar_sesion(matriz):
    print("\n--- Registrar nueva sesión ---")
    id_cliente = input("ID del cliente: ").strip().upper()
    while id_cliente == "" or id_existe(matriz, id_cliente):
        if id_cliente == "":
            print("   El ID no puede estar vacío.")
        else:
            print("   Ese ID ya existe. Escriba uno diferente.")
        id_cliente = input("ID del cliente: ").strip().upper()

    duracion = leer_entero("Duración de la sesión (segundos): ")
    clics = leer_entero("Número de clics: ")

    matriz.append([id_cliente, duracion, clics])
    nivel = clasificar_compromiso(duracion, clics)
    print(f"Sesión registrada. Compromiso del cliente {id_cliente}: {nivel}")


def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Ver informe de compromiso")
    print("2. Registrar una nueva sesión")
    print("3. Salir")


def main():
    print("Herramienta de evaluación de compromiso de sesiones")
    opcion = ""
    while opcion != "3":
        mostrar_menu()
        opcion = input("Seleccione una opción (1-3): ").strip()
        if opcion == "1":
            mostrar_informe(sesiones)
        elif opcion == "2":
            agregar_sesion(sesiones)
        elif opcion == "3":
            print("Gracias por usar el programa. ¡Hasta pronto!")
        else:
            print("Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    main()

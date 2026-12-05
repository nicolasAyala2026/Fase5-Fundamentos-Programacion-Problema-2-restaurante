# ==============================================================================
# FASE 5 - EVALUACIÓN FINAL POA
# CURSO: FUNDAMENTOS DE PROGRAMACIÓN (213022)
# PROBLEMA 2: MENÚ DE RESTAURANTE (APLICACIÓN DE PROMOCIONES)
# Código Fuente: Autoría propia
# ==============================================================================

# 1. DEFINICIÓN DE CONSTANTES DE LA PROMOCIÓN
CATEGORIA_OBJETIVO = "Plato Fuerte"  # Categoría a la que aplica el descuento
PRECIO_UMBRAL = 20000                 # Precio mínimo para recibir el descuento
PORCENTAJE_DESCUENTO = 0.15          # 15% de descuento (equivalente a 0.15)


def calcular_precio_final(precio_base, categoria, cat_objetivo, umbral):
    """
    Calcula el precio final de un producto aplicando un 15% de descuento
    si pertenece a la categoría objetivo y supera el precio umbral.
    """
    if categoria == cat_objetivo and precio_base > umbral:
        descuento = precio_base * PORCENTAJE_DESCUENTO
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base
        
    return precio_final


def main():
    # 2. DEFINICIÓN DE LA MATRIZ CON LOS PRODUCTOS DEL MENÚ
    # Formato por fila: [Nombre del producto, Categoría, Precio base]
    menu_restaurante = [
        ["Sopa Criolla", "Entrada", 12000],
        ["Bandeja Paisa", "Plato Fuerte", 28000],
        ["Pollo a la Plancha", "Plato Fuerte", 22000],
        ["Jugo Natural de Mango", "Bebida", 8000],
        ["Postre Tres Leches", "Postre", 14000],
        ["Churrasco Especial", "Plato Fuerte", 35000]
    ]

    # 3. ENCABEZADO DEL INFORME EN CONSOLA
    print("=" * 70)
    print("           RESTAURANTE EL BUEN SABOR - INFORME DE MENÚ")
    print("=" * 70)
    print(f"Promoción activa: 15% Dcto en '{CATEGORIA_OBJETIVO}' > ${PRECIO_UMBRAL:,.0f} COP")
    print("-" * 70)
    print(f"{'PRODUCTO':<25} | {'CATEGORÍA':<15} | {'P. BASE':<10} | {'P. FINAL':<10}")
    print("-" * 70)

    # 4. RECORRIDO DE LA MATRIZ Y CÁLCULO DE PRECIOS
    for producto in menu_restaurante:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        # Llamamos a la función para obtener el precio final
        precio_final = calcular_precio_final(precio_base, categoria, CATEGORIA_OBJETIVO, PRECIO_UMBRAL)

        # Imprimimos la fila correspondiente con formato limpio
        print(f"{nombre:<25} | {categoria:<15} | ${precio_base:<9,.0f} | ${precio_final:<9,.0f}")

    print("=" * 70)


# Punto de entrada del programa
if __name__ == "__main__":
    main()
import json
from datetime import datetime


def cargar_ventas(ruta_archivo):
    """Lee el archivo JSON y devuelve la lista de ventas."""
    with open(ruta_archivo, "r", encoding="utf-8") as archivo:
        return json.load(archivo)


def calcular_total_venta(venta):
    """Devuelve precio * cantidad para una venta."""
    return venta["precio"] * venta["cantidad"]


def ventas_por_categoria(ventas):
    """
    Agrupa las ventas por categoría.
    Devuelve un dict: { "categoria": total_euros }
    """
    categorias = {}

    for venta in ventas:
        categoria = venta["categoria"]
        total = calcular_total_venta(venta)

        if categoria in categorias:
            categorias[categoria] += total
        else:
            categorias[categoria] = total

    return categorias


def producto_mas_vendido(ventas):
    """Devuelve el nombre del producto con mayor ingreso total."""
    mejor_producto = ""
    mayor_total = 0

    for venta in ventas:
        total = calcular_total_venta(venta)

        if total > mayor_total:
            mayor_total = total
            mejor_producto = venta["producto"]

    return mejor_producto, mayor_total


def ventas_en_fecha(ventas, fecha_str):
    """Filtra ventas de una fecha específica (formato YYYY-MM-DD)."""
    return [venta for venta in ventas if venta["fecha"] == fecha_str]


def guardar_informe(informe, ruta):
    """Guarda el informe en un archivo JSON."""
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(informe, f, indent=2, ensure_ascii=False)


def main():
    ventas = cargar_ventas("ventas.json")

    total_ventas = len(ventas)
    ingresos_totales = sum(calcular_total_venta(v) for v in ventas)

    categorias = ventas_por_categoria(ventas)
    producto_top, valor_top = producto_mas_vendido(ventas)

    print("\n============================")
    print("   INFORME DE VENTAS")
    print("============================\n")

    print(f"Total de ventas: {total_ventas}")
    print(f"Ingresos totales: {ingresos_totales:.2f} €\n")

    print("--- Por categoría ---")
    for cat, total in categorias.items():
        print(f"{cat}: {total:.2f} €")

    print(f"\nProducto más rentable: {producto_top} ({valor_top:.2f} €)\n")

    print("--- Ventas del 16/01/2026 ---")
    ventas_fecha = ventas_en_fecha(ventas, "2026-01-16")

    for v in ventas_fecha:
        total = calcular_total_venta(v)
        print(f"- {v['producto']}: {total:.2f} €")

    informe = {
        "generado_en": datetime.now().isoformat(),
        "total_ventas": total_ventas,
        "ingresos_totales": round(ingresos_totales, 2),
        "por_categoria": {k: round(v, 2) for k, v in categorias.items()},
        "producto_top": producto_top
    }

    guardar_informe(informe, "informe.json")


if __name__ == "__main__":
    main()
def calcular(precio: float, tipo: str) -> float:
    """
    Calcula el precio final aplicando descuentos según el tipo de cliente y el monto.

    Utiliza el patrón de Cláusulas de Guarda (Guard Clauses / Early Return) para
    validar las condiciones de forma temprana y aplanar por completo la lógica.

    Args:
        precio (float): Precio base del producto o servicio.
        tipo (str): Tipo de cliente ('VIP', 'Normal', u otro).

    Returns:
        float: 
            - 0.0 si el precio no es válido (menor o igual a 0).
            - -1.0 si el tipo de cliente es desconocido (distinto de 'VIP' y 'Normal').
            - Precio original si el tipo es 'Normal'.
            - Precio con 20% de descuento (precio * 0.8) si es 'VIP' y precio > 500.
            - Precio con 10% de descuento (precio * 0.9) si es 'VIP' y precio <= 500.
    """
    # 1. Cláusula de guarda: Precio inválido (menor o igual a cero)
    if precio <= 0:
        return 0.0

    # 2. Cláusula de guarda: Tipo de cliente no reconocido
    if tipo not in ("VIP", "Normal"):
        return -1.0

    # 3. Cláusula de guarda: Cliente Normal (sin descuento)
    if tipo == "Normal":
        return float(precio)

    # 4. Cláusula de guarda: Cliente VIP con compra mayor a 500 (20% descuento)
    if precio > 500:
        return precio * 0.8

    # 5. Caso restante: Cliente VIP con compra menor o igual a 500 (10% descuento)
    return precio * 0.9


if __name__ == "__main__":
    print(f"Descuento VIP (> 500): {calcular(600, 'VIP')}")
    print(f"Descuento VIP (<= 500): {calcular(300, 'VIP')}")
    print(f"Cliente Normal: {calcular(600, 'Normal')}")
    print(f"Precio inválido: {calcular(-50, 'VIP')}")
    print(f"Tipo desconocido: {calcular(600, 'Desconocido')}")

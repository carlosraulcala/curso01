def calcular(precio, tipo):
    if precio > 0:
        if tipo == "VIP":
            if precio > 500:
                return precio * 0.8
            else:
                return precio * 0.9
        else:
            if tipo == "Normal":
                return precio
            else:
                return -1
    else:
        return 0

print(f"Descuento VIP: {calcular(600, 'VIP')}")
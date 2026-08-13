def guardar_user(n, e, edad_num):
    print("Guardando usuario...")
    # Falla silenciosamente si el email no tiene @
    if "@" not in e:
        print("Email invalido")
    else:
        # Pánico si no es un número
        if edad_num < 18:
            print("Es menor")
        else:
            print("Usuario guardado exitosamente")

# Provocará un Crash (TypeError) porque 'veinte' es texto y no se puede evaluar en edad_num < 18
guardar_user("Ana", "ana@mail.com", "veinte") 
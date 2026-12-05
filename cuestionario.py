def hacer_preguntas(preguntas):
    puntos = 0
    total = len(preguntas)

    print("=== CUESTIONARIO DE CULTURA GENERAL ===\n")

    for i, item in enumerate(preguntas, start=1):
        print(f"Pregunta {i} [{item['categoria']}]: {item['pregunta']}")
        for opcion, texto in item["opciones"].items():
            print(f"  {opcion}) {texto}")

        respuesta = input("Tu respuesta: ").strip().upper()
        if respuesta == item["correcta"].upper():
            print("¡Correcto! +1 punto.\n")
            puntos += 1
        else:
            print(f"Incorrecto. La respuesta correcta era {item['correcta']}.\n")

    print(f"Resultado final: {puntos} de {total} puntos.")


def obtener_preguntas():
    preguntas = []
    # Integrante 1 (rama: rama-historia) agregará aquí sus 3 preguntas de Historia
    # Integrante 2 (rama: rama-ciencia) agregará aquí sus 3 preguntas de Ciencia
    # Integrante 3 (rama: rama-cine-deportes) agregará aquí sus 3 preguntas de Cine/Deportes
    return preguntas


if __name__ == "__main__":
    banco_preguntas = obtener_preguntas()
    hacer_preguntas(banco_preguntas)
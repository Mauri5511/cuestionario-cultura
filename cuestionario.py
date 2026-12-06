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
    preguntas.extend([
        {
            "categoria": "Historia",
            "pregunta": "¿En qué año cayó el Muro de Berlín?",
            "opciones": {"A": "1987", "B": "1989", "C": "1991", "D": "1979"},
            "correcta": "B",
        },
        {
            "categoria": "Historia",
            "pregunta": "¿Quién fue el primer presidente de México?",
            "opciones": {"A": "Benito Juárez", "B": "Guadalupe Victoria", "C": "Miguel Hidalgo", "D": "Porfirio Díaz"},
            "correcta": "B",
        },
        {
            "categoria": "Historia",
            "pregunta": "¿Qué civilización construyó Machu Picchu?",
            "opciones": {"A": "Maya", "B": "Azteca", "C": "Inca", "D": "Olmeca"},
            "correcta": "C",
        },
       # AQUÍ EMPIEZAN LAS PREGUNTAS DE CIENCIA
        {
            "categoria": "Ciencia",
            "pregunta": "¿Cuál es el símbolo químico del Oro?",
            "opciones": {"A": "Ag", "B": "Fe", "C": "Au", "D": "Pb"},
            "correcta": "C",
        },
        {
            "categoria": "Ciencia",
            "pregunta": "¿Cuál es el planeta más grande del sistema solar?",
            "opciones": {"A": "Marte", "B": "Júpiter", "C": "Saturno", "D": "Neptuno"},
            "correcta": "B",
        },
        {
            "categoria": "Ciencia",
            "pregunta": "¿Qué gas es esencial para la respiración humana?",
            "opciones": {"A": "Nitrógeno", "B": "Dióxido de carbono", "C": "Helio", "D": "Oxígeno"},
            "correcta": "D",
        }, 
    ])
    return preguntas


if __name__ == "__main__":
    banco_preguntas = obtener_preguntas()
    hacer_preguntas(banco_preguntas)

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
        # aqui empiezan las preguntas de cine/deportes
        {
            "categoria": "Cine/Deportes",
            "pregunta": "¿Qué película ganó el Óscar a Mejor Película en 1998 dirigida por James Cameron?",
            "opciones": {"A": "Avatar", "B": "Titanic", "C": "Gladiador", "D": "El Padrino"},
            "correcta": "B",
        },
        {
            "categoria": "Cine/Deportes",
            "pregunta": "¿Cada cuántos años se celebran los Juegos Olímpicos de Verano?",
            "opciones": {"A": "2 años", "B": "3 años", "C": "4 años", "D": "5 años"},
            "correcta": "C",
        },
        {
            "categoria": "Cine/Deportes",
            "pregunta": "¿Cuántos jugadores por equipo hay en la cancha durante un partido de fútbol?",
            "opciones": {"A": "9", "B": "10", "C": "11", "D": "12"},
            "correcta": "C",
        },
    ])
    return preguntas


if __name__ == "__main__":
    banco_preguntas = obtener_preguntas()
    hacer_preguntas(banco_preguntas)

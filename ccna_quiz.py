import json
import random
import os
import sys

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def load_data(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error cargando datos: {e}")
        sys.exit(1)

def run_quiz(questions):
    random.shuffle(questions)
    score = 0
    total = len(questions)

    print("=== Cuestionario Interactivo CCNA Modulos 4-8 ===")
    print(f"Se han cargado {total} preguntas.")
    try:
        num_to_ask = input("¿Cuántas preguntas desea responder? (Enter para todas): ")
        if num_to_ask.strip():
            num_to_ask = min(int(num_to_ask), total)
            questions = questions[:num_to_ask]
            total = num_to_ask
    except ValueError:
        pass

    for i, q in enumerate(questions):
        clear_screen()
        print(f"Pregunta {i+1} de {total}")
        print("-" * 30)
        print(q['question'])
        print()

        # Shuffle options
        options = list(q['options'])
        random.shuffle(options)

        correct_indices = []
        for idx, opt in enumerate(options):
            label = chr(65 + idx) # A, B, C...
            print(f"{label}) {opt}")
            if opt in q['answer']:
                correct_indices.append(label)

        print()
        if len(q['answer']) > 1:
            print(f"(Seleccione {len(q['answer'])} opciones, ej: AB)")
        else:
            print("(Seleccione una opción, ej: A)")

        user_input = input("Su respuesta: ").strip().upper()

        # Convert user input to sorted list of chars
        user_answers = sorted(list(set(user_input)))
        correct_answers = sorted(correct_indices)

        is_correct = user_answers == correct_answers

        if is_correct:
            print("\n✅ ¡CORRECTO!")
            score += 1
        else:
            print(f"\n❌ INCORRECTO. La respuesta correcta era: {''.join(correct_answers)}")

        if q['explanation']:
            print(f"\nExplicación: {q['explanation']}")

        input("\nPresione Enter para continuar...")

    clear_screen()
    print("=== Resultados Finales ===")
    print(f"Puntaje: {score} / {total}")
    percentage = (score / total) * 100 if total > 0 else 0
    print(f"Porcentaje: {percentage:.2f}%")
    print("-" * 30)
    print("¡Gracias por estudiar!")

def main():
    data = load_data('ccna_quiz_data.json')
    if not data:
        print("No hay preguntas disponibles.")
        return

    try:
        run_quiz(data)
    except KeyboardInterrupt:
        print("\n\nSaliendo del cuestionario...")

if __name__ == "__main__":
    main()

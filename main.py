import random

# -- [configurations] --

OPTIONS = ("piedra", "papel", "tijera")
RANDOM_CHOICE_PROBABILITY = 0.5


def generate_computer_choice(player_choice):
    if random.random() < RANDOM_CHOICE_PROBABILITY:
        return random.choice(OPTIONS)

    if player_choice == "piedra":
        return "papel"
    elif player_choice == "papel":
        return "tijera"
    else:
        return "piedra"


def main():
    if not 0 <= RANDOM_CHOICE_PROBABILITY <= 1:
        raise ValueError("La probabilidad debe estar entre 0 y 1")

    print("=== Piedra, papel o tijera :D ===")

    player_wins = 0
    computer_wins = 0
    continue_playing = True
    round_number = 1

    while continue_playing:
        print(f"Ronda {round_number}")

        player_choice = input(
            "Elige: piedra, papel o tijera: "
        ).strip().lower()

        if player_choice not in OPTIONS:
            print("Opción no válida.")
            continue

        computer_choice = generate_computer_choice(player_choice)

        print(f"Computadora eligió: {computer_choice}")

        round_number += 1

        if player_choice == computer_choice:
            print("¡Empate!")

        elif (
            (player_choice == "piedra" and computer_choice == "tijera")
            or (player_choice == "papel" and computer_choice == "piedra")
            or (player_choice == "tijera" and computer_choice == "papel")
        ):
            print("¡Ganaste!")
            player_wins += 1

        else:
            print("¡Perdiste!")
            computer_wins += 1

        continue_playing = (
            input("¿Quieres jugar otra ronda? (s/n): ").strip().lower() == "s"
        )

    print("=== Resultados finales ===")
    print(f"Jugador: {player_wins} | Computadora: {computer_wins}")


if __name__ == "__main__":
    main()
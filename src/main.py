import random
from typing import Tuple


def monty_hall_problem(change: bool = True) -> bool:
    """Simulates one round of the Monty Hall problem.

    In the Monty Hall game, there are three doors: behind one is a car (the prize)
    and behind the other two are goats. The player first chooses one door.
    The host then opens one of the remaining doors that has a goat behind it.
    The player can then choose to either keep their original choice or switch to
    the other unopened door.

    This function simulates the game once and returns whether the player wins the car.

    :param change: If True, the player switches their choice after the host opens a door.
            If False, the player keeps their original choice.
            Defaults to True.
            defaults to True
    :return: True if the player wins the car, False otherwise.
    """
    options = ['Car', 'Goat', 'Goat']
    random.shuffle(options)

    user_choice = random.choice(range(3))

    if change:
        host_choice = [i for i in range(3) if i != user_choice and options[i] != 'Car'].pop()
        final_choice = [i for i in range(3) if i != user_choice and i != host_choice].pop()
    else:
        final_choice = user_choice

    return options[final_choice] == 'Car'


def simulate_game(repeat: int) -> Tuple[int, int]:
    """Simulates multiple rounds of the Monty Hall problem.

    This function repeats the Monty Hall game for a given number of rounds
    and counts the number of times the player wins when they:
        1. Keep their initial choice.
        2. Switch to the other unopened door.

    :param repeat: Number of times to repeat the Monty Hall simulation.
    :return: A tuple containing:
             - num_of_keep_winning: number of wins when keeping the initial choice.
             - num_of_change_winning: number of wins when switching doors.
    """

    num_of_change_winning = sum([1 for _ in range(repeat) if monty_hall_problem(True)])
    num_of_keep_winning = sum([1 for _ in range(repeat) if monty_hall_problem(False)])
    return num_of_keep_winning, num_of_change_winning


if __name__ == '__main__':
    winning_score = 0
    repeat = int(input('How many times you want to repeat the game? '))

    num_of_keep_winning, num_of_change_winning = simulate_game(repeat)
    print(f"""The winning percent if you change your choice: {(num_of_keep_winning / repeat) * 100}
          And if you keep your choice: {(num_of_change_winning / repeat) * 100}
""")

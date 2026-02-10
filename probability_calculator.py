import copy
import random


class Hat:
    def __init__(self, **kwargs):
        """
        Inicializa un `Hat` con bolas indicadas por keyword args.
        Ejemplo: Hat(red=3, blue=2)
        """
        self.contents = []
        for color, count in kwargs.items():
            for _ in range(count):
                self.contents.append(color)

    def draw(self, num_balls):
        """
        Extrae `num_balls` bolas al azar del sombrero.
        Si `num_balls` >= número de bolas, devuelve todas las bolas y deja el sombrero vacío.
        """
        if num_balls >= len(self.contents):
            drawn = self.contents.copy()
            self.contents = []
            return drawn

        drawn = []
        for _ in range(num_balls):
            idx = random.randint(0, len(self.contents) - 1)
            drawn.append(self.contents.pop(idx))

        return drawn


def experiment(hat, expected_balls, num_balls_drawn, num_experiments):
    """
    Realiza `num_experiments` experimentos y estima la probabilidad de que,
    al dibujar `num_balls_drawn` bolas, se obtengan al menos las cantidades
    indicadas en `expected_balls`.

    Retorna la probabilidad (float).
    """
    success_count = 0

    for _ in range(num_experiments):
        hat_copy = copy.deepcopy(hat)
        drawn = hat_copy.draw(num_balls_drawn)

        counts = {}
        for b in drawn:
            counts[b] = counts.get(b, 0) + 1

        ok = True
        for color, req in expected_balls.items():
            if counts.get(color, 0) < req:
                ok = False
                break

        if ok:
            success_count += 1

    return success_count / num_experiments


if __name__ == "__main__":
    # Pruebas sencillas
    print("=" * 60)
    print("Hat Class Tests")
    print("=" * 60)

    hat1 = Hat(yellow=3, blue=2, green=6)
    print(f"Hat1 contents (sorted): {sorted(hat1.contents)}")
    print(f"Total balls: {len(hat1.contents)} (esperado 11)")

    print()
    hat2 = Hat(red=5, orange=4)
    initial = len(hat2.contents)
    drawn = hat2.draw(3)
    print(f"Inicial: {initial}, Dibujo: {len(drawn)}, Restan: {len(hat2.contents)} (esperado 6)")

    print()
    hat3 = Hat(red=2, blue=1)
    all_balls = hat3.draw(10)
    print(f"Se pidieron 10 de 3 bolas, obtenidas: {len(all_balls)} (esperado 3), restan: {len(hat3.contents)} (esperado 0)")

    print()
    print("Experiment Function Tests")
    print()
    hat = Hat(black=6, red=4, green=3)
    prob = experiment(hat=hat, expected_balls={"red": 2, "green": 1}, num_balls_drawn=5, num_experiments=2000)
    print(f"Probabilidad aproximada: {prob:.3f} (varía por aleatoriedad)")

    print()
    hatA = Hat(red=5, blue=4)
    prob2 = experiment(hat=hatA, expected_balls={"red": 2}, num_balls_drawn=3, num_experiments=1000)
    print(f"Probabilidad de al menos 2 rojas (3 dibujadas): {prob2:.3f}")

    print()
    hatB = Hat(red=2, blue=1)
    prob3 = experiment(hat=hatB, expected_balls={"red": 2, "blue": 1}, num_balls_drawn=3, num_experiments=1000)
    print(f"Probabilidad de sacar todas las bolas: {prob3:.3f} (esperado cercano a 1.0)")

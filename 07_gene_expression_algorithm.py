"""Gene Expression Algorithm (GEA) for House Price Prediction.

Evolves binary chromosomes that express into mathematical pricing formulas
from historical house data (Area, Bedrooms -> Price).
"""

import random

# Historical house data: (Area in sq.ft, Bedrooms, Price in Rs.)
HOUSE_DATA = [
    (800, 1, 4_200_000),
    (1000, 3, 5_600_000),
    (1200, 2, 6_400_000),
    (1200, 3, 6_600_000),
    (1500, 4, 8_300_000),
    (1800, 2, 9_400_000),
    (2000, 4, 10_800_000),
]

CHROMOSOME_LENGTH = 15  # 5 bits (Area coeff) + 1 bit (op) + 5 bits (Bedrooms coeff) + 4 bits (bias)


def get_input(prompt: str, default, cast_type):
    raw = input(f"{prompt} [default {default}]: ").strip()
    return cast_type(raw) if raw else default


def format_inr(amount: float) -> str:
    """Format an integer Rupee amount using the Indian numbering system."""
    n = int(round(amount))
    sign = "-" if n < 0 else ""
    s = str(abs(n))
    if len(s) <= 3:
        return f"Rs. {sign}{s}"
    last_three = s[-3:]
    rest = s[:-3]
    groups = []
    while len(rest) > 2:
        groups.append(rest[-2:])
        rest = rest[:-2]
    if rest:
        groups.append(rest)
    return f"Rs. {sign}{','.join(reversed(groups))},{last_three}"


def gray_to_int(bits: list[int]) -> int:
    """Decode a Gray-coded bit slice into an integer to avoid Hamming cliffs."""
    gray = int("".join(map(str, bits)), 2)
    value = gray
    shift = gray >> 1
    while shift:
        value ^= shift
        shift >>= 1
    return value


def express_gene(chromosome: list[int]) -> tuple[int, str, int, int]:
    """Express binary chromosome into (w_area, op, w_bedrooms, bias)."""
    area_idx = gray_to_int(chromosome[0:5])
    op = "+" if chromosome[5] == 0 else "-"
    bed_idx = gray_to_int(chromosome[6:11])
    bias_idx = gray_to_int(chromosome[11:15])

    w_area = area_idx * 500
    w_bed = bed_idx * 50_000
    bias = (bias_idx - 7) * 100_000
    return w_area, op, w_bed, bias


def evaluate_formula(params: tuple[int, str, int, int], area: float, bedrooms: int) -> float:
    w_area, op, w_bed, bias = params
    bed_term = w_bed * bedrooms if op == "+" else -w_bed * bedrooms
    return w_area * area + bed_term + bias


def format_formula(params: tuple[int, str, int, int]) -> str:
    w_area, op, w_bed, bias = params
    formula = f"Price = {w_area} * Area {op} {w_bed} * Bedrooms"
    if bias > 0:
        formula += f" + {bias}"
    elif bias < 0:
        formula += f" - {abs(bias)}"
    return formula


def prediction_error(chromosome: list[int]) -> float:
    params = express_gene(chromosome)
    total_err = sum(
        abs(evaluate_formula(params, area, beds) - price)
        for area, beds, price in HOUSE_DATA
    )
    return total_err / len(HOUSE_DATA)


def tournament_selection(population: list[list[int]], errors: list[float], k: int = 3) -> list[int]:
    candidates = random.sample(list(zip(population, errors)), k=min(k, len(population)))
    return min(candidates, key=lambda item: item[1])[0][:]


def crossover(p1: list[int], p2: list[int], rate: float = 0.85) -> tuple[list[int], list[int]]:
    if random.random() < rate and len(p1) > 1:
        c1, c2 = [], []
        for b1, b2 in zip(p1, p2):
            if random.random() < 0.5:
                c1.append(b1)
                c2.append(b2)
            else:
                c1.append(b2)
                c2.append(b1)
        return c1, c2
    return p1[:], p2[:]


def mutate(chromosome: list[int], rate: float = 0.12) -> list[int]:
    return [1 - bit if random.random() < rate else bit for bit in chromosome]


def main():
    print("=== Gene Expression Algorithm: House Price Prediction ===\n")

    # Input population size, generations, and target house features
    pop_size = max(2, get_input("Enter population size", 20, int))
    generations = max(1, get_input("Enter number of generations", 100, int))
    area = get_input("Enter house area (sq.ft)", 1200.0, float)
    bedrooms = get_input("Enter number of bedrooms", 3, int)

    # Initialize random chromosomes
    population = [
        [random.randint(0, 1) for _ in range(CHROMOSOME_LENGTH)]
        for _ in range(pop_size)
    ]

    best_chrom = population[0][:]
    best_error = prediction_error(best_chrom)

    # Evolve expression formulas
    for gen in range(1, generations + 1):
        errors = [prediction_error(chrom) for chrom in population]

        for chrom, err in zip(population, errors):
            if err < best_error:
                best_error = err
                best_chrom = chrom[:]

        # Elitism: preserve best chromosome
        new_population = [best_chrom[:]]
        while len(new_population) < pop_size:
            p1 = tournament_selection(population, errors)
            p2 = tournament_selection(population, errors)
            c1, c2 = crossover(p1, p2)
            new_population.append(mutate(c1))
            if len(new_population) < pop_size:
                new_population.append(mutate(c2))

        population = new_population

        if gen == 1 or gen % 20 == 0 or gen == generations:
            print(f"Generation {gen:3d} | Best MAE = {format_inr(best_error)}")

    best_params = express_gene(best_chrom)
    predicted_price = evaluate_formula(best_params, area, bedrooms)

    print("\nBest formula:")
    print(format_formula(best_params))
    print(f"\nPredicted house price: {format_inr(predicted_price)}")


if __name__ == "__main__":
    main()


"""
Sample Output (using default inputs):
=== Gene Expression Algorithm: House Price Prediction ===

Enter population size [default 20]:
Enter number of generations [default 100]:
Enter house area (sq.ft) [default 1200.0]:
Enter number of bedrooms [default 3]:
Generation   1 | Best MAE = Rs. 6,21,429
Generation  20 | Best MAE = Rs. 0
Generation  40 | Best MAE = Rs. 0
Generation  60 | Best MAE = Rs. 0
Generation  80 | Best MAE = Rs. 0
Generation 100 | Best MAE = Rs. 0

Best formula:
Price = 5000 * Area + 200000 * Bedrooms

Predicted house price: Rs. 66,00,000
"""

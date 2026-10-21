import json
import random
import uuid
from datetime import datetime, timedelta
from collections import defaultdict

random.seed(42)

SEXES = ["m", "f"]


def new_uuid():
    return str(uuid.uuid4())


def unix_timestamp(dt):
    return int(dt.timestamp())


def create_plant(sex, planted_at, male_parent=None, female_parent=None):
    return {
        "uuid": new_uuid(),
        "sex": sex,
        "male_parent": male_parent or "00000000-0000-0000-0000-000000000000",
        "female_parent": female_parent or "00000000-0000-0000-0000-000000000000",
        "is_pollinated": male_parent is not None and female_parent is not None,
        "partner": "00000000-0000-0000-0000-000000000000",
        "planted_timestamp": unix_timestamp(planted_at),
    }


def generate_family_tree(
    founders_per_sex=5,
    children_per_pair=4,
    generations=4,
):
    plants = []

    start_date = datetime(2026, 1, 1)

    # Create founder plants.
    males = []
    females = []

    for _ in range(founders_per_sex):
        plant = create_plant(
            sex="m",
            planted_at=start_date + timedelta(days=random.randint(0, 180)),
        )
        plants.append(plant)
        males.append(plant)

    for _ in range(founders_per_sex):
        plant = create_plant(
            sex="f",
            planted_at=start_date + timedelta(days=random.randint(0, 180)),
        )
        plants.append(plant)
        females.append(plant)

    # Pair founders and create later generations.
    current_males = males
    current_females = females

    for generation in range(1, generations):
        next_males = []
        next_females = []

        random.shuffle(current_males)
        random.shuffle(current_females)

        pair_count = min(len(current_males), len(current_females))

        for i in range(pair_count):
            father = current_males[i]
            mother = current_females[i]

            # Set partner links.
            father["partner"] = mother["uuid"]
            mother["partner"] = father["uuid"]

            for _ in range(children_per_pair):
                child_sex = random.choice(SEXES)

                parent_planted_at = datetime.fromtimestamp(
                    max(
                        father["planted_timestamp"],
                        mother["planted_timestamp"],
                    )
                )

                child_planted_at = parent_planted_at + timedelta(
                    days=random.randint(180, 700)
                )

                child = create_plant(
                    sex=child_sex,
                    planted_at=child_planted_at,
                    male_parent=father["uuid"],
                    female_parent=mother["uuid"],
                )

                plants.append(child)

                if child_sex == "m":
                    next_males.append(child)
                else:
                    next_females.append(child)

        current_males = next_males
        current_females = next_females

    return plants


def write_json(plants, filename="plants.json"):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(plants, file, indent=4)


# def create_dot_file(plants, filename="plant_family.dot"):
#     lookup = {plant["uuid"]: plant for plant in plants}

#     with open(filename, "w", encoding="utf-8") as file:
#         file.write("digraph PlantFamily {\n")
#         file.write('    rankdir=TB;\n')
#         file.write('    node [shape=box, style="rounded,filled"];\n\n')

#         # Plant nodes.
#         for plant in plants:
#             short_id = plant["uuid"][:8]
#             color = "lightblue" if plant["sex"] == "m" else "lightpink"

#             file.write(
#                 f'    "{plant["uuid"]}" '
#                 f'[label="{short_id}\\n{plant["sex"]}", fillcolor="{color}"];\n'
#             )

#         file.write("\n")

#         # Parent-to-child relationships.
#         for plant in plants:
#             child_id = plant["uuid"]

#             male_parent = plant["male_parent"]
#             female_parent = plant["female_parent"]

#             if male_parent in lookup:
#                 file.write(
#                     f'    "{male_parent}" -> "{child_id}" '
#                     '[label="father"];\n'
#                 )

#             if female_parent in lookup:
#                 file.write(
#                     f'    "{female_parent}" -> "{child_id}" '
#                     '[label="mother"];\n'
#                 )

#         # Partner relationships.
#         written_pairs = set()

#         for plant in plants:
#             partner = plant["partner"]

#             if partner in lookup:
#                 pair = tuple(sorted([plant["uuid"], partner]))

#                 if pair not in written_pairs:
#                     file.write(
#                         f'    "{pair[0]}" -> "{pair[1]}" '
#                         '[dir=both, style=dashed, color=gray, label="partner"];\n'
#                     )
#                     written_pairs.add(pair)

#         file.write("}\n")


if __name__ == "__main__":
    plants = generate_family_tree(
        founders_per_sex=5,
        children_per_pair=4,
        generations=4,
    )

    write_json(plants)
    # create_dot_file(plants)

    print(f"Generated {len(plants)} plants.")
    print("JSON saved to plant_family.json")
    print("Graphviz tree saved to plant_family.dot")

import itertools

def readfile(filename:str):
    with open(filename, 'r') as f:
        round_count = int(f.readline())
        round_poins = [int(x) for x in f.readline().split(" ")]
        goal_points = int(f.readline())

    return round_count, round_poins, goal_points

def search_prefix_rounds(round_count, round_points, goal_points):
    general_insignificant_rounds = []   # rounds start at 0 not 1
    prefix_insignificant_rounds = []

    # loop Rounds
    for round, points in enumerate(round_points):
        general_round_significant = True

        # Loop possible prefix rounds
        for prefix_sequence in itertools.product((0,1), repeat=round):
            prefix_round_significant = True

            # loop rest of the game
            for suffix_sequence in itertools.product((0,1), repeat=round_count - round):
                sequence = prefix_sequence + suffix_sequence
                sum_points = sum(sequence[k]*round_points[k] for k in range(round_count))

                if (sum_points - points >= goal_points) != (sum_points >= goal_points):
                    prefix_round_significant = False
                    break

            if prefix_round_significant:
                prefix_insignificant_rounds.append((prefix_sequence, round))
            else:
                general_round_significant = False

        if general_round_significant:
            general_insignificant_rounds.append(round)

    return general_insignificant_rounds, prefix_insignificant_rounds

# def search_all_rounds(round_count, round_points, goal_points):
#     for round, points in enumerate(round_points):
#         round_significant = True
#         for sequence in itertools.product((0,1), repeat=round_count):
#             sum_points = sum(sequence[k]*round_points[k] for k in range(round_count))
#             if (sum_points - points >= goal_points) != (sum_points >= goal_points):
#                 round_significant = False
#                 break
#         if round_significant:
#             print(round)

if __name__ == "__main__":
    for i in range(7):
        filename = f"testfiles/punkte0{i}.txt"
        round_count, round_points, goal_points = readfile(filename)
        print()
        print(filename)
        # print(round_count, round_points, goal_points) 

        general_insignificant_rounds, prefix_insignificant_rounds = search_prefix_rounds(round_count, round_points, goal_points)

        # format output
        print("Eine unwichtige Runde mit Spielverlauf:")

        if prefix_insignificant_rounds:
            print("\tVerlauf:", prefix_insignificant_rounds[0][0])
            print("\tUnwichtige Runde:", prefix_insignificant_rounds[0][1] + 1)
        else:
            print("\tKeine gefunden.")

        print("Unwichtige Runden bei jedem Spielverlauf:")

        if general_insignificant_rounds:
            print("\t", *[k+1 for k in general_insignificant_rounds])
        else:
            print("\tKeine gefunden.")

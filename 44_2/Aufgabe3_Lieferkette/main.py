import heapq

def read_input(filename:str):
	with open(filename,'r') as f:
		time_limit = int(f.readline())
		required_work_steps = int(f.readline())
		number_of_plants_per_work_step = [int(x) for x in f.readline().split()]
		number_of_plants = int(f.readline())

		plant_work_step = [int(f.readline().split()[1]) for _ in range(number_of_plants)]
		plant_work_step.insert(0, 0)
		plant_work_step.append(required_work_steps+1)

		number_of_streets = int(f.readline())

		street_map = {plantid : [] for plantid in range(number_of_plants + 2)}
		for street_idx in range(number_of_streets):
			street = f.readline().split()
			start_plant = int(street[0]) if street[0] != "S" else 0
			end_plant = int(street[1]) if street[1] != "T" else number_of_plants+1
			time = int(street[2])

			street_map[start_plant].append((end_plant, time))
			street_map[end_plant].append((start_plant, time))

	return time_limit, required_work_steps, plant_work_step, street_map

def get_path_string(path, end_plant):
	path_string = ""
	for element in path:
		if isinstance(element, tuple):
			if element[0] == 0: path_string += f"[S {element[1]}] "
			elif element[0] == end_plant: path_string += "T "
			else: path_string += f"[{element[0]} {element[1]}] "
		else:
			if element == 0: path_string += f"S "
			elif element == end_plant: path_string += "T "
			else: path_string += f"{element} "
	return path_string

def format_output(time_limit, start_to_end_distances, start_to_end_path, alternative_routes, start_plant, end_plant):

	result_string = ""

	distance_start_to_end = start_to_end_distances[end_plant]
	result_string += f"{distance_start_to_end}\n"
	result_string += get_path_string(start_to_end_path, end_plant) + "\n"

	max_distance = 0

	for plant in start_to_end_path:
		if isinstance(plant, tuple):
			distance = alternative_routes[plant[0]-1][1] + start_to_end_distances[plant[0]]
			if distance > max_distance: max_distance = distance
			result_string += str(distance) + "\n"
			result_string += get_path_string(alternative_routes[plant[0] - 1][0], end_plant) + "\n"

	if max_distance > time_limit: result_string = "UNMOEGLICH"
	else: result_string = f"MOEGLICH\n{max_distance}\n\n" + result_string

	return result_string

def get_possible_next_plants(street_map, plant, next_work_step, plant_work_step):
	next_plants = [plant_id for plant_id in range(len(plant_work_step)) if plant_work_step[plant_id] == next_work_step]

	priority_queue = [(0, plant)]
	distances = {iter_plant: float('inf') for iter_plant in street_map}
	distances[plant] = 0
	previous = {iter_plant: None for iter_plant in street_map}

	while priority_queue:
		current_distance, current_plant = heapq.heappop(priority_queue)

		if current_distance > distances[current_plant]: continue

		for neighbor, weight in street_map[current_plant]:
			distance = current_distance + weight

			if distance < distances[neighbor]:
				distances[neighbor] = distance
				previous[neighbor] = current_plant
				heapq.heappush(priority_queue, (distance, neighbor))

	for plant_id in next_plants:
		current_plant = plant_id

		path = []
		while current_plant is not None:
			path.append(current_plant)
			current_plant = previous[current_plant]
		path.reverse()

		yield path, distances[plant_id]

def find_shortest_path_fail_to_end(street_map, start_plant, end_plant, first_work_step, plant_work_step):
	priority_queue = [(0, start_plant)]
	distances = {plant: float('inf') for plant in street_map}
	distances[start_plant] = 0
	path_to_plant = {plant: None for plant in street_map}

	while priority_queue:
		current_distance, current_plant = heapq.heappop(priority_queue)
		next_work_step = plant_work_step[current_plant] + 1 if current_plant != start_plant else first_work_step

		if current_plant == end_plant: break
		if current_distance > distances[current_plant]: continue

		for neighbor_path, weight in get_possible_next_plants(street_map, current_plant, next_work_step, plant_work_step):
			neighbor = neighbor_path[-1]
			distance = current_distance + weight

			if distance < distances[neighbor]:
				distances[neighbor] = distance
				path_to_plant[neighbor] = neighbor_path
				heapq.heappush(priority_queue, (distance, neighbor))

	path = []
	current_plant = end_plant

	while current_plant is not None:
		if path_to_plant[current_plant] is None:
			path.append(current_plant)
			break
		add_to_path = path_to_plant[current_plant][1:-1]
		add_to_path.append((current_plant, plant_work_step[current_plant]))
		add_to_path.reverse()
		path += add_to_path
		current_plant = path_to_plant[current_plant][0]
	path.reverse()

	if isinstance(path[-1], tuple): path[-1] = path[-1][0]
	if path[0] != start_plant: path = []

	return path, distances

def find_shortest_path_start_to_end(street_map, start_plant, end_plant, plant_work_step, alternative_distances, highest_allowed_distance):
	priority_queue = [(0, start_plant)]
	distances = {plant: float('inf') for plant in street_map}
	distances[start_plant] = 0
	path_to_plant = {plant: None for plant in street_map}

	while priority_queue:
		current_distance, current_plant = heapq.heappop(priority_queue)
		next_work_step = plant_work_step[current_plant] + 1

		if current_plant == end_plant: break
		if current_distance > distances[current_plant]: continue

		for neighbor_path, weight in get_possible_next_plants(street_map, current_plant, next_work_step, plant_work_step):
			neighbor = neighbor_path[-1]
			distance_to_neighbor = current_distance + weight


			if neighbor != end_plant:
				is_in_time_when_strike = current_distance + alternative_distances[neighbor-1] <= highest_allowed_distance
			else: is_in_time_when_strike = True

			if distance_to_neighbor < distances[neighbor] and is_in_time_when_strike:
				distances[neighbor] = distance_to_neighbor
				path_to_plant[neighbor] = neighbor_path
				heapq.heappush(priority_queue, (distance_to_neighbor, neighbor))

	path = []
	current_plant = end_plant

	while current_plant is not None:
		if path_to_plant[current_plant] is None:
			path.append(current_plant)
			break
		add_to_path = path_to_plant[current_plant][1:-1]
		add_to_path.append((current_plant, plant_work_step[current_plant]))
		add_to_path.reverse()
		path += add_to_path
		current_plant = path_to_plant[current_plant][0]
	path.reverse()

	if isinstance(path[-1], tuple): path[-1] = path[-1][0]
	if path[0] != start_plant: path = []

	return path, distances


def generate_all_alternative_routes(street_map, end_plant, plant_work_step):
	for plant_id in range(1, end_plant):
		path, distances = find_shortest_path_fail_to_end(street_map, plant_id, end_plant, plant_work_step[plant_id], plant_work_step)
		yield path, distances[end_plant]

def main(filename:str, output_filename:str):
	time_limit, required_work_steps, plant_work_step, street_map = read_input(filename)
	start_plant = 0
	end_plant = len(plant_work_step) - 1

	alternative_routes = list(generate_all_alternative_routes(street_map, end_plant, plant_work_step))
	alternative_distances = [route[1] for route in alternative_routes]

	start_to_end_path, start_to_end_distances = find_shortest_path_start_to_end(street_map, start_plant, end_plant, plant_work_step, alternative_distances, time_limit)

	with open(output_filename, "a") as f: f.close()
	with open(output_filename, "w") as output_file:
		output_file.write(format_output(time_limit, start_to_end_distances, start_to_end_path, alternative_routes, start_plant, end_plant))

# import sys, time
# name = sys.argv[1]
# start_time = time.time()
# input_filename = f"testfiles/{name}.txt"
# output_filename = f"testfiles_out/{name}_out.txt"
# main(input_filename, output_filename)
# print(f"{name} finished in {time.time() - start_time} seconds")
# exit()

if __name__ == "__main__":
	import time
	start_time = time.time()
	i = "03"
	input_filename = f"testfiles/lieferung{i}.txt"
	output_filename = f"testfiles_out/lieferung{i}_out.txt"
	main(input_filename, output_filename)
	print(f"Process finished in {time.time() - start_time} seconds")
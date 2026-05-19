import copy

from Figure import Figure

def read_file(filename:str) -> tuple[Figure, Figure]:
	f_start = Figure()
	f_end = Figure()
	with open(filename, 'r') as f:
		s, z = tuple(f.readline().split(" "))
		s, z = int(s), int(z)
		figure_str = []
		for i in range(z*2-1):
			figure_str.append(f.readline())
		f_start.init_figure(figure_str, s, z)

		f.readline()

		s, z = tuple(f.readline().split(" "))
		s, z = int(s), int(z)
		figure_str = []
		for i in range(z*2-1):
			figure_str.append(f.readline())
		f_end.init_figure(figure_str, s, z)

	return f_start, f_end

def print_out_solution(final_path, lookup):
	erg = ""
	if not final_path:
		erg = "n\n"
		return erg

	erg += "y\n"

	n = len(final_path)
	erg += f"{n}\n"

	for figure_id in final_path:
		figure = lookup[figure_id[0]]
		s, z = max(figure.vertices, key = lambda x: x[0])[0]+1, max(figure.edges, key = lambda x: x[1])[1]+1
		erg += f"{s} {z}\n"

		for y in range(z):
			if y != z-1: next_line = ""
			for x in range(s):
				if (x, y) not in figure.vertices:
					if x != s-1:
						erg += ".."
						if y != z-1: next_line += ".."
					else:
						erg += "."
						if y != z - 1: next_line += "."
					continue

				erg += "o" if figure_id[1] != (x,y) else "#"
				if x != s-1:
					if figure.edges[(x, y)][1] == 1: erg += "-"
					else: erg += "."
				if y != z - 1:
					if figure.edges[(x, y)][2] == 1: next_line += "|"
					else: next_line += "."
					if x != s-1: next_line += "."

			if y != z-1: erg += "\n" + next_line + "\n"
		erg += "\n\n"

	return erg

def write_to_out_file(filename, out_string):
	with open(filename, "a") as f: f.close()
	with open(filename, "w") as f:
		f.write(out_string)


def search_for_path(start_figure:Figure, end_figure:Figure):

	weight = {0: 0}
	previous_figure = {0: (None, None)}

	lookup_table = [start_figure]

	queue = [0]
	while queue:
		current_figure = queue.pop(0)

		if lookup_table[current_figure] == end_figure: break

		for vertex, direction in lookup_table[current_figure].get_vertices_to_rotate():
			next_figure = copy.deepcopy(lookup_table[current_figure])
			next_figure.rotate(vertex, direction)
			next_figure.normalize()
			if next_figure.equals(lookup_table[current_figure]):
				continue

			figure_visited = False
			for idx, f in enumerate(lookup_table):
				if next_figure.equals(f):
					figure_visited = True
					next_figure_index = idx

			if not figure_visited:
				lookup_table.append(next_figure)
				next_figure_index = len(lookup_table) - 1
				weight[next_figure_index] = weight[current_figure] + 1
				previous_figure[next_figure_index] = (current_figure, vertex)
				queue.append(next_figure_index)

			if weight[next_figure_index] > weight[current_figure] + 1:
				weight[next_figure_index] = weight[current_figure] + 1
				previous_figure[next_figure_index] = (current_figure, vertex)

	return previous_figure, lookup_table

def backtrack_path(end_figure:Figure, paths, lookup):
	for f in paths:
		if end_figure.equals(lookup[f]):
			current_figure = f, None
			break
	else:
		return []

	final_path = []
	while current_figure[0] is not None:
		final_path.append(current_figure)
		current_figure = paths[current_figure[0]]
	final_path.pop(0)
	return final_path[::-1]

def main(filename_in, filename_out):
	start_figure, end_figure = read_file(filename_in)

	paths, lookup = search_for_path(start_figure, end_figure)
	final_path = backtrack_path(end_figure, paths, lookup)

	outstr = print_out_solution(final_path, lookup)
	write_to_out_file(filename_out, outstr)

if __name__ == "__main__":
	# for k in ["01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13"]:
	# 	filename_in = f"../testfiles/transform{k}.txt"
	# 	filename_out = f"../testfiles_out/transform{k}_out.txt"
	# 	main(filename_in, filename_out)
	# 	print(f"example {filename_in} has been completed!")

	a1 = "transform02"

	filename_in = f"../testfiles/{a1}.txt"
	filename_out = f"../testfiles_out/{a1}_out.txt"
	main(filename_in, filename_out)

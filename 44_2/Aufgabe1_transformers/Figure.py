class Figure:
	def __init__(self):
		self.vertices = set()
		self.edges = dict()

	def rotate(self, vertex:tuple[int,int], direction:str) -> None:

		vertices_to_rotate = [vertex]
		stack = []
		forbidden_vertices = set()

		# set from which vertices to search from
		# and prevent the algorithm from searching in the wrong direction
		if direction == "NS":
			if self.edges[vertex][0]: stack.append((vertex[0], vertex[1]-1))
			if self.edges[vertex][2]: stack.append((vertex[0], vertex[1]+1))
			forbidden_vertices.add((vertex[0]+1, vertex[1]))
			forbidden_vertices.add((vertex[0]-1, vertex[1]))
		if direction == "WO":
			if self.edges[vertex][1]: stack.append((vertex[0]+1, vertex[1]))
			if self.edges[vertex][3]: stack.append((vertex[0]-1, vertex[1]))
			forbidden_vertices.add((vertex[0], vertex[1]+1))
			forbidden_vertices.add((vertex[0], vertex[1]-1))

		# go through the lattice graph and save all the vertices that are discovered
		while stack:
			current_vertex = stack.pop()

			if current_vertex in vertices_to_rotate: continue
			if current_vertex in forbidden_vertices: return

			vertices_to_rotate.append(current_vertex)
			for idx, e in enumerate([(0, -1), (1, 0), (0, 1), (-1, 0)]):
				if self.edges[current_vertex][idx] == 1:
					new_vertex = (current_vertex[0] + e[0], current_vertex[1] + e[1])
					stack.append(new_vertex)

		# update the vertices ( 2 * x0 - x, y )
		# and edges by flipping 1 - 3 and 0 - 2

		new_vertices = set()
		new_edges = dict()
		old_vertices_len = len(self.vertices)
		for iter_vertex in vertices_to_rotate:
			if direction == "WO": new_vertex = (vertex[0] * 2 - iter_vertex[0], iter_vertex[1])
			if direction == "NS": new_vertex = (iter_vertex[0], vertex[1] * 2 - iter_vertex[1])
			# self.vertices.remove(iter_vertex)
			new_vertices.add(new_vertex)

			iter_edge = self.edges[iter_vertex]
			# del self.edges[iter_vertex]
			if direction == "WO": iter_edge[1], iter_edge[3] = iter_edge[3], iter_edge[1]
			if direction == "NS": iter_edge[2], iter_edge[0] = iter_edge[0], iter_edge[2]
			new_edges[new_vertex] = iter_edge

		for iter_vertex in self.vertices.difference(vertices_to_rotate):
			new_vertices.add(iter_vertex)
			new_edges[iter_vertex] = self.edges[iter_vertex]

		if old_vertices_len != len(new_vertices):
			return
		self.vertices = new_vertices
		self.edges = new_edges
		# for vertex, edge in zip(new_vertices, new_edges):
		# 	self.vertices.add(vertex)
		# 	self.edges[edge] = new_edges[edge]

	def normalize(self):
		# set the origin of the figure to (0, 0)
		minx = min(self.vertices, key=lambda x: x[0])[0]
		miny = min(self.vertices, key=lambda x: x[1])[1]

		new_vertices = set()
		new_edges = dict()
		for vertex in self.vertices:
			new_vertex = (vertex[0] - minx, vertex[1] - miny)
			new_vertices.add(new_vertex)
			new_edges[new_vertex] = self.edges[vertex]

		self.vertices = new_vertices
		self.edges = new_edges

	def get_vertices_to_rotate(self):
		ret = []
		for vertex in self.vertices:
			if (self.edges[vertex][0] or self.edges[vertex][2]) and (self.edges[vertex][1] or self.edges[vertex][3]):
				ret.append((vertex, "NS"))
				ret.append((vertex, "WO"))
		return ret

	def equals(self, other):
		for edge in self.edges:
			if edge in other.edges:
				if self.edges[edge] != other.edges[edge]:
					return False
			else:
				return False
		return True

	def init_figure(self, figure_str:list[str], s:int, z:int) -> None:
		for x in range(s):
			for y in range(z):
				if figure_str[y*2][x*2] != "o": continue
				self.vertices.add((x,y))
				self.edges[(x, y)] = [0, 0, 0, 0]
				if y > 0 and figure_str[y*2-1][x*2] != ".":     # is there a connection?
					self.edges[(x,y)][0] = 1                    # set the right place in E to 1
				if x < s-1 and figure_str[y*2][x*2+1] != ".":
					self.edges[(x,y)][1] = 1
				if y < z-1 and figure_str[y*2+1][x*2] != ".":
					self.edges[(x,y)][2] = 1
				if x > 0 and figure_str[y*2][x*2-1] != ".":
					self.edges[(x,y)][3] = 1



import sys

sys.setrecursionlimit(10000)


def semesters_required(num_courses, prereqs):
    graph = build_graph(num_courses, prereqs)

    distance = {}

    for course in range(num_courses):
        if len(graph[course]) == 0:
            distance[course] = 1

    for course in range(num_courses):
        traverse_distance(graph, course, distance)

    return max(distance.values())


def traverse_distance(graph, node, distance):
    if node in distance:
        return distance[node]

    max_distance = 0

    for neighbour in graph[node]:
        neighbour_distance = 1 + traverse_distance(graph, neighbour, distance)
        max_distance = max(max_distance, neighbour_distance)

    distance[node] = max_distance
    return distance[node]


def build_graph(num_courses, prereqs):
    graph = {}

    for course in range(num_courses):
        graph[course] = []

    for prereq in prereqs:
        a, b = prereq
        graph[a].append(b)

    return graph


# Test cases
num_courses = 6
prereqs = [
    (1, 2),
    (2, 4),
    (3, 5),
    (0, 5),
]
print(semesters_required(num_courses, prereqs))  # -> 3


num_courses = 5000
prereqs = []  # [(0,1), (1,2), (2,3), ..., (4998,4999)]
for i in range(num_courses - 1):
    prereqs.append((i, i + 1))
print(semesters_required(num_courses, prereqs))  # => 5000

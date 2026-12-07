from copy import deepcopy

dict_neighbors = {}
dict_neighbors_numbers = {}

dict_distance_from_edges = {}

possible_distance = []


def get_all_possible_road_distances(target_light, current_light, current_distance, already_passed_lights):
    if target_light in dict_neighbors[current_light]:
        possible_distance.append(current_distance)
        return
    
    next_distance = current_distance + 1

    if next_distance >30:
        return

    for neighbor in dict_neighbors[current_light]:
        if neighbor not in already_passed_lights:
            get_all_possible_road_distances(target_light, neighbor, next_distance, already_passed_lights + [current_light])



with open("day6/puzzle.txt","r") as f:
    lines = [line.strip() for line in f.readlines()]

    for line in lines:
        light, neighbors = line.split('-')
        neighbors = neighbors.split(',')

        if light not in dict_neighbors:
            dict_neighbors[light] = []
            dict_neighbors_numbers[light] = 0

        for neighbor in neighbors:
            dict_neighbors_numbers[light] +=1
            dict_neighbors[light].append(neighbor)

            if neighbor not in dict_neighbors:
                dict_neighbors[neighbor] = [light]
                dict_neighbors_numbers[neighbor] = 1
            else:
                dict_neighbors_numbers[neighbor] +=1
                dict_neighbors[neighbor].append(light)


    # find the edges of square (edge is light with only two neighbors)
    edges = []
    for light in dict_neighbors_numbers.keys():
        if dict_neighbors_numbers[light] == 2:
            edges.append(light)

    # find suspectible middle (lights with 4 neighbors)



    for edge in edges:
        seen_lights = []

        current_lights = list(dict_neighbors[edge])

        current_distance = 1

        while len(current_lights):
            next_lights = []

            for light in current_lights:
                seen_lights.append(light)
                if light not in dict_distance_from_edges:
                    dict_distance_from_edges[light] = {}
                dict_distance_from_edges[light][edge] = current_distance

                for neighbor in dict_neighbors[light]:
                    if neighbor not in seen_lights and neighbor not in next_lights:
                        next_lights.append(neighbor) 

            current_lights = deepcopy(next_lights ) 
            current_distance += 1 

    for middle in possible_middles:
        all_distances_from_edges = set(dict_distance_from_edges[middle].values())

        if len(list(all_distances_from_edges)) == 1:
            print(middle)

    pt1 = (47,30)
    pt2 = (29,59)
    pt3 = (56,35)

    edge1 = edges[0]

    max = 0
    farest
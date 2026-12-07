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

    possible_middles = []
    for light in dict_neighbors_numbers.keys():
        if dict_neighbors_numbers[light] == 4:
            possible_middles.append(light)


    # a middle is light with 4 neighbors, and he have the same nearset distance with the edges

    # for possible_middle in possible_middles:
    #     nearest_distance = []
    #     for edge in edges:
    #         possible_distance = []
    #         for neighbor in dict_neighbors[possible_middle]:
    #             get_all_possible_road_distances(edge, neighbor,1, [possible_middle])
    #         nearest_distance.append(min(possible_distance))
    #     print(nearest_distance)
    #     break


    edge = '3'
    seen_lights = []

    current_lights = list(dict_neighbors[edge])

    current_distance = 1
    found_2026 = False
    while not found_2026 and len(current_lights):
        next_lights = []

        if '7' in current_lights:
            found_2026 = True 
            break

        for light in current_lights:
            seen_lights.append(light)
            # if light not in dict_distance_from_edges:
            #     dict_distance_from_edges[light] = {}
            # dict_distance_from_edges[light][edge] = current_distance

            for neighbor in dict_neighbors[light]:
                if neighbor not in seen_lights and neighbor not in next_lights:
                    next_lights.append(neighbor) 

        current_lights = deepcopy(next_lights ) 
        current_distance += 1 

    print(current_distance)

    #after itterating here is the results

    pt1 = (11,20)
    pt2 = (10,22)
    pt3 = (12,20)

    distance_from_1 = 38
    distance_from_2 = 9
    distance_from_3 = 42

    found = False

    # x= -9
    # while(x<=9):
        

    #     x_2026 = pt2[0] + x
    #     y_2026_right = pt2[1] + 9 - abs(x)

    #     y_2026_left = pt2[1] - (9 - abs(x))


    #     if ((abs(pt1[0] - x_2026) + abs(pt1[1]-y_2026_right))==38) and  ((abs(pt3[0] - x_2026) + abs(pt3[1]-y_2026_right))==42):
    #         found= True
    #         print(x_2026, y_2026_right)
    #         break
    #     elif ((abs(pt1[0] - x_2026) + abs(pt1[1]-y_2026_left))==38) and  ((abs(pt3[0] - x_2026) + abs(pt3[1]-y_2026_left))==42):
    #         found= True
    #         print(x_2026, y_2026_left)
    #         break
    #     x+=1

    x= -2
    while(x<=2):
        

        x_2026 = pt3[0] + x
        y_2026_right = pt3[1] + 2 - abs(x)

        y_2026_left = pt3[1] - (2 - abs(x))


        if ((abs(pt2[0] - x_2026) + abs(pt2[1]-y_2026_right))==2) and  ((abs(pt1[0] - x_2026) + abs(pt1[1]-y_2026_right))==3):
            found= True
            print(x_2026, y_2026_right)
            break
        elif ((abs(pt2[0] - x_2026) + abs(pt2[1]-y_2026_left))==2) and  ((abs(pt1[0] - x_2026) + abs(pt1[1]-y_2026_left))==3):
            found= True
            print(x_2026, y_2026_left)
            break
        x+=1
    
    print(found)
    

    # for middle in possible_middles:
    #     all_distances_from_edges = set(dict_distance_from_edges[middle].values())

    #     if len(list(all_distances_from_edges)) == 1:
    #         print(middle)

    # pt1 = (47,30)
    # pt2 = (29,59)
    # pt3 = (56,35)

    # edge1 = edges[0]

    # max = 0
    # farest
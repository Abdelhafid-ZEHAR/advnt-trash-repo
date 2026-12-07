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
            print("middle",middle,"distance",all_distances_from_edges)
            square_width = list(all_distances_from_edges)[0]

    print(f"square width {square_width}")
 
    print(dict_distance_from_edges["1"])


    cordinations = {
        "1": (47,30),
        "2": (29,59),
        "3" : (56,35) }


    dict_edges_possible_cordinate = {
    }

    for edge in edges:
        print(edge)
        x = dict_distance_from_edges["1"][edge]
        x_minus = -x
        while(x_minus<=x):

            x_2026 = cordinations["1"][0] + x_minus
            y_2026_right = cordinations["1"][1] + x - abs(x_minus)

            y_2026_left = cordinations["1"][1] - (x - abs(x_minus))


            if ((abs(cordinations["2"][0] - x_2026) + abs(cordinations["2"][1]-y_2026_right))==dict_distance_from_edges["2"][edge]) and  ((abs(cordinations["3"][0] - x_2026) + abs(cordinations["3"][1]-y_2026_right))==dict_distance_from_edges["3"][edge]):
                found= True
                print(x_2026, y_2026_right)
                
            elif ((abs(cordinations["2"][0] - x_2026) + abs(cordinations["2"][1]-y_2026_left))==dict_distance_from_edges["2"][edge]) and  ((abs(cordinations["3"][0] - x_2026) + abs(cordinations["3"][1]-y_2026_left))==dict_distance_from_edges["3"][edge]):
                found= True
                print(x_2026, y_2026_left)
                
            x_minus+=1



    edge = '3'
    seen_lights = []

    current_lights = list(dict_neighbors[edge])

    # current_distance = 1
    # found_2026 = False
    # while not found_2026 and len(current_lights):
    #     next_lights = []

    #     if '2026' in current_lights:
    #         found_2026 = True 
    #         break

    #     for light in current_lights:
    #         seen_lights.append(light)
    #         # if light not in dict_distance_from_edges:
    #         #     dict_distance_from_edges[light] = {}
    #         # dict_distance_from_edges[light][edge] = current_distance

    #         for neighbor in dict_neighbors[light]:
    #             if neighbor not in seen_lights and neighbor not in next_lights:
    #                 next_lights.append(neighbor) 

    #     current_lights = deepcopy(next_lights ) 
    #     current_distance += 1 

    # print(current_distance)

    #after itterating here is the results

    # pt1 = (47,30)
    # pt2 = (29,59)
    # pt3 = (56,35)

    # distance_from_1 = 38
    # distance_from_2 = 9
    # distance_from_3 = 42

    # found = False

    # x= -9
    # while(x<=9):
        

    #     x_2026 = pt2[0] + x
    #     y_2026_right = pt2[1] + 9 - abs(x)

    #     y_2026_left = pt2[1] - (9 - abs(x))


    #     if ((abs(pt1[0] - x_2026) + abs(pt1[1]-y_2026_right))==38) and  ((abs(pt3[0] - x_2026) + abs(pt3[1]-y_2026_right))==42):
    #         found= True
    #         print(x_2026, y_2026_right)
            
    #     elif ((abs(pt1[0] - x_2026) + abs(pt1[1]-y_2026_left))==38) and  ((abs(pt3[0] - x_2026) + abs(pt3[1]-y_2026_left))==42):
    #         found= True
    #         print(x_2026, y_2026_left)
            
    #     x+=1

    # x= -42
    # while(x<=42):
        

    #     x_2026 = pt3[0] + x
    #     y_2026_right = pt3[1] + 42 - abs(x)

    #     y_2026_left = pt3[1] - (42 - abs(x))


    #     if ((abs(pt2[0] - x_2026) + abs(pt2[1]-y_2026_right))==9) and  ((abs(pt1[0] - x_2026) + abs(pt1[1]-y_2026_right))==38):
    #         found= True
    #         print(x_2026, y_2026_right)
            
    #     elif ((abs(pt2[0] - x_2026) + abs(pt2[1]-y_2026_left))==9) and  ((abs(pt1[0] - x_2026) + abs(pt1[1]-y_2026_left))==38):
    #         found= True
    #         print(x_2026, y_2026_left)
            
    #     x+=1
    
    # print(found)
    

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
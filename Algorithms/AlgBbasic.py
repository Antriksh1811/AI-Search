
import os
import sys
import time
import random
from multiprocessing import Pool


def read_file_into_string(input_file, ord_range):
    the_file = open(input_file, 'r') 
    current_char = the_file.read(1) 
    file_string = ""
    length = len(ord_range)
    while current_char != "":
        i = 0
        while i < length:
            if ord(current_char) >= ord_range[i][0] and ord(current_char) <= ord_range[i][1]:
                file_string = file_string + current_char
                i = length
            else:
                i = i + 1
        current_char = the_file.read(1)
    the_file.close()
    return file_string

def remove_all_spaces(the_string):
    length = len(the_string)
    new_string = ""
    for i in range(length):
        if the_string[i] != " ":
            new_string = new_string + the_string[i]
    return new_string

def integerize(the_string):
    length = len(the_string)
    stripped_string = "0"
    for i in range(0, length):
        if ord(the_string[i]) >= 48 and ord(the_string[i]) <= 57:
            stripped_string = stripped_string + the_string[i]
    resulting_int = int(stripped_string)
    return resulting_int

def convert_to_list_of_int(the_string):
    list_of_integers = []
    location = 0
    finished = False
    while finished == False:
        found_comma = the_string.find(',', location)
        if found_comma == -1:
            finished = True
        else:
            list_of_integers.append(integerize(the_string[location:found_comma]))
            location = found_comma + 1
            if the_string[location:location + 5] == "NOTE=":
                finished = True
    return list_of_integers

def build_distance_matrix(num_cities, distances, city_format):
    dist_matrix = []
    i = 0
    if city_format == "full":
        for j in range(num_cities):
            row = []
            for k in range(0, num_cities):
                row.append(distances[i])
                i = i + 1
            dist_matrix.append(row)
    elif city_format == "upper_tri":
        for j in range(0, num_cities):
            row = []
            for k in range(j):
                row.append(0)
            for k in range(num_cities - j):
                row.append(distances[i])
                i = i + 1
            dist_matrix.append(row)
    else:
        for j in range(0, num_cities):
            row = []
            for k in range(j + 1):
                row.append(0)
            for k in range(0, num_cities - (j + 1)):
                row.append(distances[i])
                i = i + 1
            dist_matrix.append(row)
    if city_format == "upper_tri" or city_format == "strict_upper_tri":
        for i in range(0, num_cities):
            for j in range(0, num_cities):
                if i > j:
                    dist_matrix[i][j] = dist_matrix[j][i]
    return dist_matrix

def read_in_algorithm_codes_and_tariffs(alg_codes_file):
    flag = "good"
    code_dictionary = {}   
    tariff_dictionary = {}  
    if not os.path.exists(alg_codes_file):
        flag = "not_exist"  
        return code_dictionary, tariff_dictionary, flag
    ord_range = [[32, 126]]
    file_string = read_file_into_string(alg_codes_file, ord_range)  
    location = 0
    EOF = False
    list_of_items = []  
    while EOF == False: 
        found_comma = file_string.find(",", location)
        if found_comma == -1:
            EOF = True
            sandwich = file_string[location:]
        else:
            sandwich = file_string[location:found_comma]
            location = found_comma + 1
        list_of_items.append(sandwich)
    third_length = int(len(list_of_items)/3)
    for i in range(third_length):
        code_dictionary[list_of_items[3 * i]] = list_of_items[3 * i + 1]
        tariff_dictionary[list_of_items[3 * i]] = int(list_of_items[3 * i + 2])
    return code_dictionary, tariff_dictionary, flag

input_file = "AISearchfile058.txt"

if len(sys.argv) > 1:
    input_file = sys.argv[1]


path_for_city_files = os.path.join("..", "city-files")

path_to_input_file = os.path.join(path_for_city_files, input_file)
if os.path.isfile(path_to_input_file):
    ord_range = [[32, 126]]
    file_string = read_file_into_string(path_to_input_file, ord_range)
    file_string = remove_all_spaces(file_string)
    print("I have found and read the input file " + input_file + ":")
else:
    print("*** error: The city file " + input_file + " does not exist in the city-file folder.")
    sys.exit()

location = file_string.find("SIZE=")
if location == -1:
    print("*** error: The city file " + input_file + " is incorrectly formatted.")
    sys.exit()
    
comma = file_string.find(",", location)
if comma == -1:
    print("*** error: The city file " + input_file + " is incorrectly formatted.")
    sys.exit()
    
num_cities_as_string = file_string[location + 5:comma]
num_cities = integerize(num_cities_as_string)
print("   the number of cities is stored in 'num_cities' and is " + str(num_cities))

comma = comma + 1
stripped_file_string = file_string[comma:]
distances = convert_to_list_of_int(stripped_file_string)

counted_distances = len(distances)
if counted_distances == num_cities * num_cities:
    city_format = "full"
elif counted_distances == (num_cities * (num_cities + 1))/2:
    city_format = "upper_tri"
elif counted_distances == (num_cities * (num_cities - 1))/2:
    city_format = "strict_upper_tri"
else:
    print("*** error: The city file " + input_file + " is incorrectly formatted.")
    sys.exit()

dist_matrix = build_distance_matrix(num_cities, distances, city_format)
print("   the distance matrix 'dist_matrix' has been built.")

path_for_alg_codes_and_tariffs = os.path.join("..", "alg_codes_and_tariffs.txt")

code_dictionary, tariff_dictionary, flag = read_in_algorithm_codes_and_tariffs(path_for_alg_codes_and_tariffs)

if flag != "good":
    print("*** error: The text file 'alg_codes_and_tariffs.txt' does not exist.")
    sys.exit()

print("The codes and tariffs have been read from 'alg_codes_and_tariffs.txt':")


my_user_name = "ljwf69"
my_first_name = "Antriksh"
my_last_name = "Singh"
algorithm_code = "GA"


if not algorithm_code in code_dictionary:
    print("*** error: the algorithm code " + algorithm_code + " is illegal")
    sys.exit()
print("   your algorithm code is legal and is " + algorithm_code + " -" + code_dictionary[algorithm_code] + ".")

start_time = time.time()


added_note = ""


# Generate an initial population by random shuffling of the cities.
def initial_population(n_population):
    population_list = []
    cities = list(range(num_cities))
    for i in range(n_population):
        candidate_solution = list(cities) 
        random.shuffle(candidate_solution)
        population_list.append(candidate_solution)
    return population_list
        
#  Calculate the distance between cities for a given tour
def tour_distance(candidate_tour):
    total_distance = 0
    for i in range(num_cities-1):
        total_distance += dist_matrix[candidate_tour[i]][candidate_tour[i+1]]
    total_distance += dist_matrix[candidate_tour[-1]][candidate_tour[0]]
    return total_distance

# Creating an initial population's tour distances
def population_distance(population_list):
    distances = []
    for tour in population_list:
        candidate_distance = tour_distance(tour)
        distances.append(candidate_distance)
    return distances

# Creating the fitness scores for every single tour in the population, by removing the maximum distance from each of the-
# -cities in a tour and using it to calculate the probability for roulette selection.
def fitness_creation(distances):
    max_candidates_removed_list = []
    max_distance = max(distances) + 1
    for i in range(len(distances)):
        max_candidate_removed = max_distance - distances[i]
        max_candidates_removed_list.append(max_candidate_removed)
    return max_candidates_removed_list

# Implementing Roulette Selection Wheel by getting the cumulative probabilities
def fitness(population_list, max_candidates_removed_list):
    max_removed_sum = sum(max_candidates_removed_list)
    # If the max sum is 0 (i.e. on the chance we get the same tour for everything, we rerun the function)
    if max_removed_sum == 0:
        population_list = initial_population(len(population_list))
        population_distances = population_distance(population_list)
        max_removed_distances = fitness_creation(population_distances)
        return fitness(population_list, max_removed_distances)
    
    # Calculating probabilities
    probabilities = []
    for candidate in max_candidates_removed_list:
        probability = candidate / max_removed_sum
        probabilities.append(probability)

    # Calculate cumulative probabilities, ranging from 0 to 1
    cumulative_probs = []
    cumulative_sum = 0
    for probability in probabilities:
        cumulative_sum += probability
        cumulative_probs.append(cumulative_sum)
    return cumulative_probs

# Roulette Wheel Selection
def selection(total_probs, population):  
    for i, tp in enumerate(total_probs):
        rand = random.random()
        if rand <= tp:
            return population[i]

# Random Crossover
def crossover(parent_1, parent_2):
    crossover_point = random.randint(1, len(parent_1) - 1)
    child_1 = []
    child_2 = []
    child_1 = parent_1[0:crossover_point]
    child_2 = parent_2[0:crossover_point]
    for city in parent_2:
        if city not in child_1:
            child_1.append(city)
    for city in parent_1:
        if city not in child_2:
            child_2.append(city)
    
    if tour_distance(child_1) > tour_distance(child_2):
        return child_2
    else:
        return child_1

# Random Mutation
def random_mutation(child, n_probability):
    if random.random() < n_probability:
        swap_cities = random.sample(range(len(child)), 2)
        a = swap_cities[0]
        b = swap_cities[1]
        child[a], child[b] = child[b], child[a]
        return child
    else:
        return child

def genetic_algorithm(num_repeat, n_population, n_probability):
    population = initial_population(n_population)
    best_tour = None
    best_distance = float('inf')
    start_time = time.time()
    for i in range(num_repeat):
        if time.time() - start_time > 50:  # Check if 50 seconds have elapsed
            return best_tour, best_distance
        new_population = []
        population_distances = population_distance(population)
        fitness_evaluation = fitness_creation(population_distances)
        prob = fitness(population, fitness_evaluation)
        for j in range(len(population)):
            parent_1 = selection(prob, population)
            parent_2 = selection(prob, population)
            child = crossover(parent_1, parent_2)
            child = random_mutation(child, n_probability)
            new_population.append(child)
        population = new_population
        tour_distance_list = []
        for tour in population:
            tour_in_population = tour_distance(tour)
            tour_distance_list.append((tour, tour_in_population))
        
        current_best_tour, current_best_distance = min(tour_distance_list, key=lambda x: x[1])
        population = new_population
        if current_best_distance < best_distance:
            best_distance = current_best_distance
            best_tour = current_best_tour
    return best_tour, best_distance


tour, tour_length = genetic_algorithm(100, 2000, 0.01)

end_time = time.time()
elapsed_time = round(end_time - start_time, 1)

if algorithm_code == "GA":
    try: max_it
    except NameError: max_it = None
    try: pop_size
    except NameError: pop_size = None
    if added_note != "":
        added_note = added_note + "\n"
    added_note = added_note + "The parameter values are 'max_it' = " + str(max_it) + " and 'pop_size' = " + str(pop_size) + "."

if algorithm_code == "AC":
    try: max_it
    except NameError: max_it = None
    try: num_ants
    except NameError: num_ants = None
    if added_note != "":
        added_note = added_note + "\n"
    added_note = added_note + "The parameter values are 'max_it' = " + str(max_it) + " and 'num_ants' = " + str(num_ants) + "."

if algorithm_code == "PS":
    try: max_it
    except NameError: max_it = None
    try: num_parts
    except NameError: num_parts = None
    if added_note != "":
        added_note = added_note + "\n"
    added_note = added_note + "The parameter values are 'max_it' = " + str(max_it) + " and 'num_parts' = " + str(num_parts) + "."
    
added_note = added_note + "\nRUN-TIME = " + str(elapsed_time) + " seconds.\n"

flag = "good"
length = len(tour)
for i in range(0, length):
    if isinstance(tour[i], int) == False:
        flag = "bad"
    else:
        tour[i] = int(tour[i])
if flag == "bad":
    print("*** error: Your tour contains non-integer values.")
    sys.exit()
if isinstance(tour_length, int) == False:
    print("*** error: The tour-length is a non-integer value.")
    sys.exit()
tour_length = int(tour_length)
if len(tour) != num_cities:
    print("*** error: The tour does not consist of " + str(num_cities) + " cities as there are, in fact, " + str(len(tour)) + ".")
    sys.exit()
flag = "good"
for i in range(0, num_cities):
    if not i in tour:
        flag = "bad"
if flag == "bad":
    print("*** error: Your tour has illegal or repeated city names.")
    sys.exit()
check_tour_length = 0
for i in range(0, num_cities - 1):
    check_tour_length = check_tour_length + dist_matrix[tour[i]][tour[i + 1]]
check_tour_length = check_tour_length + dist_matrix[tour[num_cities - 1]][tour[0]]
if tour_length != check_tour_length:
    flag = print("*** error: The length of your tour is not " + str(tour_length) + "; it is actually " + str(check_tour_length) + ".")
    sys.exit()
print("You, user " + my_user_name + ", have successfully built a tour of length " + str(tour_length) + "!")
len_user_name = len(my_user_name)
user_number = 0
for i in range(0, len_user_name):
    user_number = user_number + ord(my_user_name[i])
alg_number = ord(algorithm_code[0]) + ord(algorithm_code[1])
tour_diff = abs(tour[0] - tour[num_cities - 1])
for i in range(0, num_cities - 1):
    tour_diff = tour_diff + abs(tour[i + 1] - tour[i])
certificate = user_number + alg_number + tour_diff
local_time = time.asctime(time.localtime(time.time()))
output_file_time = local_time[4:7] + local_time[8:10] + local_time[11:13] + local_time[14:16] + local_time[17:19]
output_file_time = output_file_time.replace(" ", "0")
script_name = os.path.basename(sys.argv[0])
if len(sys.argv) > 2:
    output_file_time = sys.argv[2]
output_file_name = script_name[0:len(script_name) - 3] + "_" + input_file[0:len(input_file) - 4] + "_" + output_file_time + ".txt"

f = open(output_file_name,'w')
f.write("USER = {0} ({1} {2}),\n".format(my_user_name, my_first_name, my_last_name))
f.write("ALGORITHM CODE = {0}, NAME OF CITY-FILE = {1},\n".format(algorithm_code, input_file))
f.write("SIZE = {0}, TOUR LENGTH = {1},\n".format(num_cities, tour_length))
f.write(str(tour[0]))
for i in range(1,num_cities):
    f.write(",{0}".format(tour[i]))
f.write(",\nNOTE = {0}".format(added_note))
f.write("CERTIFICATE = {0}.\n".format(certificate))
f.close()
print("I have successfully written your tour to the tour file:\n   " + output_file_name + ".")

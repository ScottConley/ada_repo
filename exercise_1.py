'''Exercise 1'''


import csv
import numpy as np
from pokemon_class import Pokemon


FILE_PATH = "pokemon.csv"


# 1. How many grass pokemon are there?


def q1(pokemon_list):

    print("<-----Question 1----->\n")

    count = 0

    for pokemon in pokemon_list:
        if pokemon.Type1 == "Grass" or pokemon.Type2 == "Grass":
            count += 1

    print(f'There are {count} grass pokemon.\n')


# 2. What type has the most Pokemon?


def q2(pokemon_list):
    
    print("<-----Question 2----->\n")

    p_type_counts = {}

    for pokemon in pokemon_list:
        for p_type in set((pokemon.Type1, pokemon.Type2)):
            if p_type:
                p_type_counts[p_type] = p_type_counts.get(p_type, 0) + 1

    top_type = max(p_type_counts, key=p_type_counts.get)
    print(f"The most common type is {top_type} with {p_type_counts[top_type]}\n")


# 3. Find the types with average defense above 90


def q3(pokemon_list):

    print("<-----Question 3----->\n")
    
    def_by_type = {}

    for pokemon in pokemon_list:
        for p_type in set((pokemon.Type1, pokemon.Type2)):
            if p_type != "":
                if p_type not in def_by_type:
                    def_by_type[p_type] = []

                def_by_type[p_type].append(pokemon.Defense)


    highest_avg = 0
    best_type = ""

    for p_type in def_by_type:
        def_list = def_by_type[p_type]
        average = sum(def_list) / len(def_list)

        if average > 90:
            print(f"{p_type}: {average:.1f} Defense on average")

        if average > highest_avg:
            highest_avg = average
            best_type = p_type

    print(f"Highest overall: {best_type}: {highest_avg:.1f}\n")
    

# 4. What is the sum of the Dark type special attack average
# and the Ice type speed average, divided by the Normal
# type hitpoint average?

def q4(pokemon_list):


    print("<-----Question 4----->\n")


    sp_atk_by_type = {}
    sp_atk_avg_by_type = {} 

    for pokemon in pokemon_list:
        for p_type in set((pokemon.Type1, pokemon.Type2)):
            if p_type != "":
                if p_type not in sp_atk_by_type:
                    sp_atk_by_type[p_type] = []

                sp_atk_by_type[p_type].append(pokemon.Sp_Attack)


    for p_type in sp_atk_by_type:
        sp_atk_list = sp_atk_by_type[p_type]
        average = sum(sp_atk_list) / len(sp_atk_list)
        sp_atk_avg_by_type[p_type] = average


    speed_by_type = {}
    speed_avg_by_type = {} 


    for pokemon in pokemon_list:
        for p_type in set((pokemon.Type1, pokemon.Type2)):
            if p_type != "":
                if p_type not in speed_by_type:
                    speed_by_type[p_type] = []

                speed_by_type[p_type].append(pokemon.Speed)


    for p_type in speed_by_type:
        speed_list = speed_by_type[p_type]
        average = sum(speed_list) / len(speed_list)
        speed_avg_by_type[p_type] = average


    hp_by_type = {}
    hp_avg_by_type = {}


    for pokemon in pokemon_list:
        for p_type in set((pokemon.Type1, pokemon.Type2)):
            if p_type != "":
                if p_type not in hp_by_type:
                    hp_by_type[p_type] = []

                hp_by_type[p_type].append(pokemon.HP)


    for p_type in hp_by_type:
        hp_list = hp_by_type[p_type]
        average = sum(hp_list) / len(hp_list)
        hp_avg_by_type[p_type] = average


    q4_ans = ((sp_atk_avg_by_type["Dark"] + speed_avg_by_type["Ice"]) /  hp_avg_by_type["Normal"]
)
    print(f"Dark sp_atk avg + Ice spd avg / Normal hp avg is: {q4_ans}\n")


# 5. What is the pokemon type with the lowest avg sp defense?


def q5(pokemon_list):

    print("<-----Question 5----->\n")

    sp_def_by_type = {}
    sp_def_avg_by_type = {} 

    for pokemon in pokemon_list:
        for p_type in set((pokemon.Type1, pokemon.Type2)):
            if p_type != "":
                if p_type not in sp_def_by_type:
                    sp_def_by_type[p_type] = []

                sp_def_by_type[p_type].append(pokemon.Sp_Defense)


    for p_type in sp_def_by_type:
        sp_def_list = sp_def_by_type[p_type]
        average = sum(sp_def_list) / len(sp_def_list)
        sp_def_avg_by_type[p_type] = average


    lowest_type = ""
    lowest_avg = 999

    for p_type in sp_def_avg_by_type:
        if sp_def_avg_by_type[p_type] < lowest_avg:
            lowest_avg = sp_def_avg_by_type[p_type]
            lowest_type = p_type


    print(f"The lowest avg Sp. Defense is {lowest_type}: with {lowest_avg}\n")


# 6. What is the most common Pokemon type?
def q6(pokemon_list):

    print("<-----Question 6----->\n")

    p_type_counts = {}

    for pokemon in pokemon_list:
        p_type = pokemon.Type1
        if p_type:
            p_type_counts[p_type] = p_type_counts.get(p_type, 0) + 1

    top_type = max(p_type_counts, key=p_type_counts.get)
    print(f"The most common primary type is {top_type} with {p_type_counts[top_type]}\n")


# 7. What's the tankiest pokemon?


def q7(pokemon_list):

    print("<-----Question 7----->\n")

    q_hp = np.quantile([pokemon.HP for pokemon in pokemon_list], 0.90)
    q_def = np.quantile([pokemon.Defense for pokemon in pokemon_list], 0.90)
    q_spdef = np.quantile([pokemon.Sp_Defense for pokemon in pokemon_list], 0.90)

    def_dict = {}

    for pokemon in pokemon_list:
        if pokemon.HP >= q_hp and pokemon.Defense >= q_def and pokemon.Sp_Defense >= q_spdef:
            def_stat_total = (pokemon.HP + pokemon.Defense + pokemon.Sp_Defense)
            def_dict[pokemon.Name] = def_stat_total

    sorted_def_dict = sorted(def_dict.items(), key = lambda pokemon: pokemon[1], reverse = True)
    if sorted_def_dict:
        highest = sorted_def_dict[0][1]

        for name, score in sorted_def_dict:
            if score == highest:
                print(f"{name} has a total defensive score of {score} and is quite tanky!")

    print()


# 8. What is the pokemon with the highest defense stat from each generation


def q8(pokemon_list):

    print("<-----Question 8----->\n")


    highest_def_by_gen = {}

    for pokemon in pokemon_list:
        gen = pokemon.Gen

        if gen not in highest_def_by_gen or pokemon.Defense > highest_def_by_gen[gen].Defense:
            highest_def_by_gen[gen] = pokemon

    result = {}

    for gen, max_def in highest_def_by_gen.items():
        result[gen] = {
            "Name": max_def.Name,
            "Defense": max_def.Defense
        }


    for gen, pokemon in sorted(result.items()):
        print(f"Gen {gen} top def: {pokemon['Name']} at {pokemon['Defense']}")


# 9. What type has the greatest number of stats that are closest to
# the mean for each stat?


def q9(pokemon_list):


    print("<-----Question 9----->\n")


    stats = ["HP", "Attack", "Defense", "Sp_Attack", "Sp_Defense", "Speed"]
    means = {}

    
    for stat in stats:
        total = 0 
        for pokemon in pokemon_list:
            total += getattr(pokemon, stat)
        means[stat] = total / len(pokemon_list)


    tally_per_type = {}


    for stat in stats:
        stat_mean = means[stat]
        min_dist = min(abs(getattr(pokemon, stat) - stat_mean) for pokemon in pokemon_list)        


        for pokemon in pokemon_list:
            if abs(getattr(pokemon, stat) - stat_mean) == min_dist:
                for p_type in set((pokemon.Type1, pokemon.Type2)):
                    if p_type != "":
                        tally_per_type[p_type] = tally_per_type.get(p_type, 0) + 1


    top_stat = max(tally_per_type, key = tally_per_type.get)


    print(f"The most average type is...\n{top_stat}")


    water_row = [
        pokemon for pokemon in pokemon_list
        if top_stat in (pokemon.Type1, pokemon.Type2) 
    ]


    print(F"Averages for {top_stat} ({len(water_row)} pokemon):")

    for stat in stats:
        total = 0
        for item in water_row:
            total += getattr(item, stat)

        type_avg = total / len(water_row)
        print(f" {stat}: {type_avg:.1f} (Overall mean: {means[stat]:.1f})")

def main():
    with open(FILE_PATH, "r", newline = "\n") as f:
        f_read = csv.reader(f)

        pokemon_list = []

        for row in csv.reader(f):
            pokemon_list.append(Pokemon(*row)) 

        q1(pokemon_list)
        q2(pokemon_list)
        q3(pokemon_list)
        q4(pokemon_list)
        q5(pokemon_list)
        q6(pokemon_list)
        q7(pokemon_list)
        q8(pokemon_list)
        q9(pokemon_list)

if __name__ == "__main__":
    main()

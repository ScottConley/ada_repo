'''Project Euler 54'''


import pe54_classes  


FILE_PATH = "0054_poker.txt"
player_1 =  []
player_2 =  []

def poker_list():


    with open(FILE_PATH, "r", newline = "\n") as f:
        for row in f:
            player_1.append(row[0:14].split(" "))
            player_2.append(row[15:-1].split(" "))
            

    for p1_card, p2_card in zip(player_1, player_2)

    return player_1, player_2       


poker_list()
print(player_1[0])
print(player_2[0])


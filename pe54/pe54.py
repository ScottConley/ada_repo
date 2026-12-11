'''Project Euler 54'''


import pe54_classes  


FILE_PATH = "0054_poker.txt"


def main():
    player_1 =  []
    player_2 =  []


    with open(FILE_PATH, "r", newline = "\n") as f:
        for row in f:
            player_1.append(row[0:14].split(" "))
            player_2.append(row[15:-1].split(" "))
            

    for p1_hand, p2_hand in zip(player_1, player_2):


        # alias the hands to just p1 and p2
        p1 = pe54_classes.Hand(p1_hand, "Player 1")
        p2 = pe54_classes.Hand(p2_hand, "Player 2")


        # anything we put after p1/p2 will only happen
        # for that hand!
        p1.list_cards()
        p2.list_cards()

        # only doing this once for demo purposes
        break


    return player_1, player_2       


main()

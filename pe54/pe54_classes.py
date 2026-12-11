'''Project Euler 54 Classes'''


class Card:

    value_map = {
        "T": 10,
        "J": 11,
        "Q": 12,
        "K": 13,
        "A": 14
    }

    suit_map = {
        "C": ♣,
        "D": ♦,
        "H": ♥,
        "S": ♠ 
    }

    def __init__(self, value, suit):
        self.value = value
        self.suit = suit,

    def value_map(self.value):
        if not isdigit(self.value):
            self.value = value_map[self.value]


class Hand()

'''Project Euler 54 Classes'''


class Card:
    value_map = {
        "T": 10,
        "J": 11,
        "Q": 12,
        "K": 13,
        "A": 14
    }

    def __init__(self, card):
        card_value = card[0]
        if card_value.isdigit():
            self.value = int(card_value)
        else:
            self.value = self.value_map[card_value]

        self.suit = card[1]


    def __str__(self):
        return f"{self.value}{self.suit}"


class Hand:
    def __init__(self, cards, player_name = "Player"):
        self.cards = [Card(card) for card in cards] 
        self.player_name = player_name # Default to Player


    def list_cards(self):
        # Demonstrate that cards is a list!
        for i, card in enumerate(self.cards, 1):
            print(f"{self.player_name} card {i}: {card}")

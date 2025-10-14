from enum import Enum

class Suit(str, Enum):
    CLUBS = "C" # PAUS
    HEARTS = "H" # COPAS
    SPADES = "S" # ESPADAS
    DIAMONDS = "D" # OUROS

class CardValue(str, Enum):
    ACE = "A"
    TWO = "2"
    THREE = "3"
    FOUR = "4"
    FIVE = "5"
    SIX = "6"
    SEVEN = "7"
    EIGHT = "8"
    NINE = "9"
    TEN = "10"
    KNIGHT = "J"
    QUEEN = "Q"
    KING = "K"


class Card:
    def __init__(self, value, suit):
        self.value = value
        self.suit = suit

    def append_to_previous_card(value, suit): # recebe info da carta a ser anexada
        if (value == next.value):
            ...
            # if (this->suit_color != other_card_suit_color ):
                # linka essa carta nova na self.card
        else:
            print('movimento não aceito, tente novamente')

    def move_to_previous_card():
        ...
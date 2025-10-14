from cell import Cell
from card import Card

class Freecell(Cell):
    def __init__(self):
        self.current_card = []

    def accept_new_card(card):
        current_card = [Card.VALUE, Card.SUIT]
        Cell.is_available = False
        return current_card, Cell.is_available
    
    def expel_current_card(card):
        current_card = []
        Cell.is_available = True
        return current_card, Cell.is_available

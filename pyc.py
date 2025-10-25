import collections

card_deck = collections.namedtuple('Card', ['rank','suit'])

# JQKA means Joker, Queen, King and Ace
ranks = [str(n) for n in range(2, 11)] + list('JQKA')
print(f"ranks {ranks}")
# result: ranking ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']

suits = 'diamonds spades clubs hearts'.split()
print(f"suits: {suits}")
# result: suits: ['diamonds', 'spades', 'clubs', 'hearts']

# create a full deck of cards
full_deck = [card_deck(rank, suit) for suit in suits
                                   for rank in ranks] 


print(f"Show all diamond cards: {full_deck[:13]}")
# Result: show all diamond cards in the card deck
print(f"Show all spades cards: {full_deck[13:26]}")
# Result: show all dpades in the card deck

print(f"Size of the card deck { len(full_deck)}")
# Result total number of cards in the deck
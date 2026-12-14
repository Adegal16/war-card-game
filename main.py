import random 
import matplotlib.pyplot as plt

#Creating Card class 

class Card:
    def __init__(self,suit,rank):
        self.suit = suit
        self.rank = rank

    def __str__(self):
        return f"{self.rank} of {self.suit} "


#Creating Deck class 

class Deck:
    
    def __init__(self):
        self.deck = []
        self.Suits = ["Diamonds","Spades","Clubs","Hearts"]
        self.Rank = ['Ace', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Jack', 'Queen', 'King']
        self.build()
        self.shuffle()

    #this function serve to build a 52 card deck
    def build(self):
        for i in self.Suits:
            for j in self.Rank:
                self.deck.append(Card(i,j))

    #randomly shuffle a deck of cards as per the game rules
    def shuffle(self):
        random.shuffle(self.deck)

#Creating the Hand Class

class Hand:
    rank_points = {
        "Ace" : 14,
        'Two' : 2,
        'Three' : 3,
        'Four' : 4,
        'Five' : 5,
        'Six' : 6,
        'Seven' : 7,
        'Eight' : 8,
        'Nine' : 9 ,
        'Ten' : 10 ,
        'Jack' : 11 ,
        'Queen' : 12,
        'King' : 13 
    }

    def card_value(self,card):
        return self.rank_points[card.rank]

    def __init__(self):
        self.hand = []

#Creating the Player class 

class Player:

    def __init__(self,name):
        self.name = name 
        self.hand = Hand()





def play_round(player1,player2,pile = None):

    if pile is None :
        pile = []
        
    
    if player1.hand.card_value(player1.hand.hand[0]) > player2.hand.card_value(player2.hand.hand[0]):
            player1.hand.hand.append(player1.hand.hand.pop(0))
            player1.hand.hand.append(player2.hand.hand.pop(0))
            player1.hand.hand.extend(pile)
            return True
    

    elif player1.hand.card_value(player1.hand.hand[0]) < player2.hand.card_value(player2.hand.hand[0]):
            player2.hand.hand.append(player2.hand.hand.pop(0))
            player2.hand.hand.append(player1.hand.hand.pop(0))
            player2.hand.hand.extend(pile)
            return True
    
    else:
        if len(player1.hand.hand) < 5 :
            player1.hand.hand.clear()
            return False

        elif len(player2.hand.hand) < 5 :
            player2.hand.hand.clear()
            return False

        pile.append(player1.hand.hand.pop(0))
        pile.append(player2.hand.hand.pop(0))

        for _ in range(3):
            pile.append(player1.hand.hand.pop(0))
            pile.append(player2.hand.hand.pop(0))

        return play_round(player1,player2,pile)






def game_play():
    Game_deck = Deck()
    Player_1 = Player("Alex")
    Player_2 = Player("Tom")
   
   
    for i in range(len(Game_deck.deck)//2):
        Player_1.hand.hand.append(Game_deck.deck[2*i+1])
        Player_2.hand.hand.append(Game_deck.deck[2*i])

    Tracker_1 = [len(Player_1.hand.hand)]
    count = 0
    while len(Player_1.hand.hand) and len(Player_2.hand.hand) and play_round(Player_1,Player_2) :
        count += 1 
        Tracker_1.append(len(Player_1.hand.hand))


    if len(Player_1.hand.hand) == 0 :
        print(f"{Player_1.name} has lost")
    
    
    if len(Player_2.hand.hand) == 0 :
            print(f"{Player_2.name} has lost")

    Tracker_2 = [len(Game_deck.deck) - x for x in Tracker_1]

    print(count)
    print(Tracker_1)

    # Ploting the hand size of each player in every round
    plt.title("Hand size over time")
    plt.xlabel("Round")
    plt.ylabel("Cards")
    plt.plot(Tracker_1, label = Player_1.name)
    plt.plot(Tracker_2, label = Player_2.name)
    plt.legend()
    plt.show()

game_play()

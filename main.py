import random
import art

def deal_card(lst):
        return random.choice(lst)

def check_blackjack(p_hand,d_hand,p_score,d_score,coins,bet):

    if len(p_hand) == 2 and len(d_hand) == 2:
        if p_score == 21:
            if d_score == 21:
                return "It's a Draw 😑!",coins
            else:
                coins += bet * 1.5
                return "Player BlackJack, You Won 😎!",coins
        else:
            if d_score == 21:
                coins *= 2/3
                return "Dealer BlackJack, You Lost 😔!",coins
            else:
                return "No BlackJack!"
            
def manage_ace(score,hand,ace):
        hand[hand.index(ace)] = 1
        score -= 10
        return score


player_chips = 100
print(art.blackjack)

while True:

    user=input("Do You Want To Play a Round of BlackJack? Type 'y' or 'n' : ").lower()

    if user=='y':
        try:
            player_bet = int(input("How much chips to bet? : "))
        except ValueError:
            print("Invalid Input!")

        if player_chips >= player_bet:
            player_hand=[]
            dealer_hand=[]
            cards=[11,2,3,4,5,6,7,8,9,10,10,10,10]

            for i in range(2):
                player_hand.append(deal_card(cards))
                dealer_hand.append(deal_card(cards))

            player_score=sum(player_hand)
            dealer_score=sum(dealer_hand)

            print(f"Your Cards : {player_hand}   Your Score : {player_score}")
            print(f"Dealer's First Card : {dealer_hand[0]}")

            result=check_blackjack(player_hand,dealer_hand,player_score,dealer_score,player_chips,player_bet)

            if result == "No BlackJack!" :
                while True:
                    choice=input("Type 'hit' to Pick a Card or Type 'stand' to Pass. : ").lower()
                    
                    if choice == "hit":
                        player_hand.append(deal_card(cards))
                        player_score = sum(player_hand)

                        if player_score > 21:
                                if 11 in player_hand:
                                    player_score = manage_ace(player_score,player_hand,ace=11)
                                else:
                                    print("You Busted, Dealer Won 😭!")
                                    player_chips -= player_bet
                                    break

                        print(f"Your Cards : {player_hand}   Your Score : {player_score}")
                        print(f"Dealer's First Card  : {dealer_hand[0]}")
                            
                    elif choice == "stand":

                        while dealer_score <= 17 :
                            dealer_hand.append(deal_card(cards))
                            dealer_score = sum(dealer_hand)

                        if dealer_score > 21:
                            if 11 in dealer_hand :
                                dealer_score = manage_ace(dealer_score,dealer_hand,ace=11)
                            else:
                                print("Dealer Busted!, You Won! 😎")
                                player_chips += player_bet
                                break

                        else:
                            if dealer_score > player_score:
                                if player_chips >= player_bet:
                                    player_chips -= player_bet
                                else:
                                    print("You are out of chips!")
                                print("You Lost, Dealer Won! 😭")
                                break

                            elif dealer_score == player_score:
                                print("It's a Draw! 😑")
                                break
                                
                            else:
                                print("Dealer Lost, You Won! 😎") 
                                player_chips += player_bet        
                                break               

                    else:
                        print("Please Enter a Valid Choice! 🙄")
                        continue

            else:
                print(result[0])
                player_chips = result[1]
                
            print(f"Your Final Hand : {player_hand}     Your Score : {player_score}")
            print(f"Dealer's Final Hand : {dealer_hand}   Dealer's Score : {dealer_score}") 
            print(f"Your Final chips : {player_chips}")

        else:
            print("Bet cannot be more than chips!")

    elif user=="n":
        print("Thanks For Visiting!. GoodBye ✌️")
        break
    
    else:
        print("Type Valid Input!")
        continue
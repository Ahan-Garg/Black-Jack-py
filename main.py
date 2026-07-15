import random
import art

def deal_card(lst):
        card=random.choice(lst)
        return card

def check_blackjack(p,d):

    if len(dealer_hand) == 2 and len(player_hand) == 2:

        if p == 21:
            if d == 21:
                return "It's a Draw 😑!"
            else:
                return " Player BlackJack, You Won 😎!"
            
        else:
            if d==21:
                return " Dealer BlackJack, You Lost 😔!"
            else:
                return "No BlackJack!"



while True:

    user=input("Do You Want To Play BlackJack Game? Type 'y' or 'n' : ").lower()
    if user=='y':

        print(art.blackjack)

        player_hand=[]
        dealer_hand=[]
        cards=[11,2,3,4,5,6,7,8,9,10,10,10,10]


        for i in range(2):

            player_hand.append(deal_card(cards))
            dealer_hand.append(deal_card(cards))

        p_score=sum(player_hand)
        d_score=sum(dealer_hand)

        print(f"Your Cards : {player_hand}   Your Score : {p_score}")
        print(f"Dealer's First Card : {dealer_hand[0]}")
        result=check_blackjack(p_score,d_score)


        if result == "No BlackJack!" :
            while True:
                choice=input("Type 'hit' to Pick a Card or Type 'stand' to Pass. : ").lower()
                    
                if choice == "hit":
                    player_hand.append(deal_card(cards))
                    p_score=sum(player_hand)

                    if p_score > 21:

                        if 11 in player_hand:
                            i=player_hand.index(11)
                            player_hand[i]=1
                            p_score-=10

                        else:
                            print("You Busted, Dealer Won! 😭")
                            break

                    print(f"Your Cards : {player_hand}   Your Score : {p_score}")
                    print(f"Dealer's First Card  : {dealer_hand[0]}")
                            
                    
                elif choice == "stand":

                    while d_score <= 17 :
                        dealer_hand.append(deal_card(cards))
                        d_score=sum(dealer_hand)

                    if d_score > 21:
                        if 11 in dealer_hand :
                            dealer_hand[dealer_hand.index(11)]=1
                            d_score -= 10

                        else:
                            print("Dealer Busted!, You Won! 😎")
                            break

                    else:
                        if d_score > p_score:
                            print("You Lost, Dealer Won! 😭")
                            break

                        elif d_score == p_score:
                            print("It's a Draw! 😑")
                            break
                                
                        else:
                            print("Dealer Lost, You Won! 😎")         
                            break               

                else:
                    print("Please Enter a Valid Choice! 🙄")
                    continue

        else:
            print(result)
            break

        print(f"Your Final Hand : {player_hand}     Your Score : {p_score}")
        print(f"Dealer's Final Hand : {dealer_hand}   Dealer's Score : {d_score}") 
    
    elif user=="n":
        print("Thanks For Visiting!. GoodBye ✌️")
        break
    
    else:
        print("Type Valid Input!")
        continue


import random
from game_data import data
from compare_art import logo,vs
def format_data(account):
    account_name = account['name']
    description=account['description']
    country=account['country']
    return f"{account_name},a {description},from {country}"
def compare(a_followers,b_followers,user_choice):
    if a_followers> b_followers:
        return user_choice=="a"
    else:
        return user_choice == 'b'
score=0
print(logo)
game_should_continue=True
A_account = random.choice(data)
B_account = random.choice(data)
while game_should_continue:
    print(f"Compare A:{format_data(A_account)}")
    print(vs)
    print(f"Against B:{format_data(B_account)}")
    a_followers=A_account['follower_count']
    b_followers=B_account['follower_count']
    user_choice=input("Who has more followers?Type 'A' or 'B':").lower()
    is_winning= compare(a_followers,b_followers,user_choice)
    if is_winning:
        score+=1
        print(f"You are right.Your score is {score}.")
        A_account = B_account
        B_account = random.choice(data)
        if A_account == B_account:
            B_account = random.choice(data)
    else:
        print(f"Sorry You lose.Your final score was {score}.")
        game_should_continue = False

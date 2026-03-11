import random
import time

def display_title():
    """Display game title with animation"""
    print("=" * 50)
    print("🎮  ROCK • PAPER • SCISSORS  🎮")
    print("=" * 50)
    time.sleep(1)

def get_player_name():
    """Get player's name"""
    name = input("\n👤 Enter your name: ").strip()
    if not name:
        return "Player"
    return name.title()

def display_rules():
    """Show game rules"""
    print("\n📋 RULES:")
    print("• Rock beats Scissors")
    print("• Paper beats Rock")
    print("• Scissors beats Paper")
    print("• First to 3 wins takes the match!")
    print("• Type 'Q' to quit anytime\n")

def show_score(player, computer, player_name):
    """Display current score"""
    print(f"\n📊 SCORE: {player_name} {player} - {computer} Computer")
    print("-" * 30)

def get_round_winner(player_choice, computer_choice):
    """Determine round winner"""
    if player_choice == computer_choice:
        return "tie"
    
    winning_combos = {
        "rock": "scissors",
        "paper": "rock", 
        "scissors": "paper"
    }
    
    if winning_combos[player_choice] == computer_choice:
        return "player"
    else:
        return "computer"

def play_round(player_choice, computer_choice):
    """Play a single round with animation"""
    choices = ["🪨  Rock", "📄  Paper", "✂️  Scissors"]
    choice_map = {"rock": 0, "paper": 1, "scissors": 2}
    
    print("\n" + "🎲" * 15)
    print(f"👤 {player_name} chose: {choices[choice_map[player_choice]]}")
    time.sleep(0.5)
    print(f"🤖 Computer chose: {choices[choice_map[computer_choice]]}")
    time.sleep(0.5)
    
    winner = get_round_winner(player_choice, computer_choice)
    
    if winner == "player":
        print("🎉 YOU WIN THIS ROUND! +1 point")
        return "player"
    elif winner == "computer":
        print("💻 COMPUTER WINS THIS ROUND!")
        return "computer"
    else:
        print("🤝 IT'S A TIE!")
        return "tie"

def show_match_result(player_score, computer_score, player_name):
    """Display match result and statistics"""
    print("\n" + "🏆" * 20)
    print("           MATCH COMPLETE!")
    print("🏆" * 20)
    
    if player_score >= 3:
        print(f"🎊 CONGRATULATIONS {player_name.upper()}! YOU WON THE MATCH! 🎊")
    else:
        print("🤖 COMPUTER WON THE MATCH! BETTER LUCK NEXT TIME! 🤖")
    
    print(f"\n📈 FINAL SCORE: {player_name} {player_score} - {computer_score} Computer")
    
    # Calculate win rate
    total_rounds = player_score + computer_score
    if total_rounds > 0:
        win_rate = (player_score / total_rounds) * 100
        print(f"📊 Win Rate: {win_rate:.1f}%")
    
    print("🏆" * 20)

# Main game
display_title()
player_name = get_player_name()
display_rules()

# Game variables
user_wins = 0
computer_wins = 0
ties = 0
round_count = 0
options = ['rock', 'paper', 'scissors']
emojis = {'rock': '🪨', 'paper': '📄', 'scissors': '✂️'}

print(f"🎯 Let's begin, {player_name}! First to 3 wins!\n")

while True:
    # Check for match winner
    if user_wins >= 3 or computer_wins >= 3:
        show_match_result(user_wins, computer_wins, player_name)
        
        # Ask for rematch
        rematch = input("\n🔄 Play again? (yes/no): ").lower()
        if rematch in ['yes', 'y']:
            user_wins = 0
            computer_wins = 0
            ties = 0
            round_count = 0
            print("\n" * 2)
            print("🔄 NEW MATCH STARTING...")
            time.sleep(1)
            continue
        else:
            break
    
    # Show current score
    show_score(user_wins, computer_wins, player_name)
    
    # Get player input
    user_input = input(f"{emojis} Your choice (rock/paper/scissors) or Q to quit: ").lower().strip()
    
    if user_input == 'q':
        break
    
    if user_input not in options:
        print("❌ Invalid choice! Please choose rock, paper, or scissors.")
        continue
    
    # Computer's choice
    random_number = random.randint(0, 2)
    computer_pick = options[random_number]
    
    # Play round
    round_count += 1
    print(f"\n📌 ROUND {round_count}")
    result = play_round(user_input, computer_pick)
    
    # Update scores
    if result == "player":
        user_wins += 1
    elif result == "computer":
        computer_wins += 1
    else:
        ties += 1
    
    time.sleep(1)

# Final goodbye
print("\n" + "👋" * 15)
print(f"Thanks for playing, {player_name}!")
print(f"Final Stats: {user_wins} Wins - {computer_wins} Losses - {ties} Ties")
print("👋" * 15)
print("Goodbye!")
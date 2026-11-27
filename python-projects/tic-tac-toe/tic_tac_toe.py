# In this script you can write your code.
# Start by writing all the functions.
# In the last part after if __name__ == "__main__": you can call the functions to play your game.
# If you run `uv run python tic_tac_toe.py` in the command line the game will start. Try it out! ;)

def PlayerMove(user_Input, Box):
    if Box[user_Input-1] == "X" or Box[user_Input-1] == "0":
        print("Position already occupied! Try again.")
        return False
    return True

def UserInput(count, Box, user_Input):
    if count % 2 == 0:
        Box[user_Input-1] = "X"
    else:
        Box[user_Input-1] = "0"

    print(f"{Box[0]}\t{Box[1]}\t{Box[2]}")
    print(f"{Box[3]}\t{Box[4]}\t{Box[5]}")
    print(f"{Box[6]}\t{Box[7]}\t{Box[8]}")

    count += 1
    return count, Box

def WinningCombination(count, user_Input, Player1Input, Player2Input):
        if count % 2 == 0:
            Player1Input.append(user_Input)
        else:
            Player2Input.append(user_Input)

        return Player1Input, Player2Input

def CheckWinner(Player1Input, Player2Input, Winning_Combination):
    for combination in Winning_Combination:
        if all(number in Player1Input for number in combination):
            return "Player 1 wins!"

        elif all(number in Player2Input for number in combination):
            return "Player 2 wins!"
    return False

def GameResult(i, Result):
    if i == 8 and not Result:
        print("It's a draw!")
        return True
    return False


# Tic-tac-toe game
if __name__ == "__main__":
    # Start a new round of Tic-tac-toe
    print("Welcome to a new round of Tic-Tac-Toe!")
    i = 0
    count = 2
    Box = [1,2,3,4,5,6,7,8,9]
    Winning_Combination = [(1, 2, 3),(4, 5, 6),(7, 8, 9),(1, 4, 7),(2, 5, 8),(3, 6, 9),(1, 5, 9),(3, 5, 7)]
    Player1Input=[]
    Player2Input=[]
    while i<9:
        user_Input = int(input("Enter the Number where you want to place: "))
        if user_Input < 1 or user_Input > 9:
            print("Please enter a number between 1 and 9.")
            continue
        if not PlayerMove(user_Input, Box):
            continue
        Player1Input, Player2Input = WinningCombination(count, user_Input, Player1Input, Player2Input)
        count, Box = UserInput(count, Box, user_Input)
        Result = CheckWinner(Player1Input, Player2Input, Winning_Combination)
        if Result:
            print(Result)
            break
        if GameResult(i, Result):
            break
        i+=1





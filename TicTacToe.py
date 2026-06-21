# Let's start with a 3x3 matrix
game_matrix = [[' ', ' ', ' '],
               [' ', ' ', ' '],
               [' ', ' ', ' ']]


# Now we need to display the contents of this matrix
# This needs to look like a game board, let's use a function
def display():
    
    print()
    i = 0
    for row in game_matrix:
        
        j = 0
        for val in row:
            print(' ' + val, end='')
            if j < 2:
                print(' |', end='')
                j += 1
        
        if i < 2:
            print('\n---+---+---')
            i += 1
    print()
    print('_________________________________\n')


# Let's write a function to get input from the user
def get_input():

    x = input('xc: ')
    while not x.isnumeric() or not 0 <= int(x) <= 2:
        x = input('xc: ')
    y = input('yc: ')
    while not y.isnumeric() or not 0 <= int(y) <= 2:
        y = input('yc: ')

    x, y = int(x), int(y)
    return x, y


# Let's display some basic info to the user
print('\nPlayer-1 is X, Player-2 is O')
display()

# Declaring variables for winner check
player = 1
rows = [0] * 3
cols = [0] * 3
d1 = d2 = 0

# Now we need to start the game
for i in range(9):

    if i % 2:
        val = 'O'
    else:
        val = 'X'

    print(f'Give the x and y coordinates of {val}')

    x, y = get_input()
    while game_matrix[x][y] != ' ':
        print('Try another spot')
        display()
        x, y = get_input()
    game_matrix[x][y] = val

    # Checking Winner    

    rows[x] += player
    cols[y] += player
    d1 += (player if x == y else 0)
    d2 += (player if x + y == 2 else 0)

    if abs(rows[x]) == 3 or abs(cols[y]) == 3 or abs(d1) == 3 or abs(d2) == 3:
        display()
        print(f'{val} wins')
        break

    display()
    player *= -1

else:
    print('Game Drawn...')
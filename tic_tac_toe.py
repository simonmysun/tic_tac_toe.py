#!/usr/bin/env python3

import random
import re

def print_board(board):
    print('')
    print('     A   B   C  ')
    print('')
    print('   +---+---+---+')
    for i in range(3):
        print('   |   |   |   |')
        print(' ', end='')
        print(i + 1, end='')
        print(' |', end='')
        for j in range(3):
            print(' ', end='')
            print(board[i][j], end='')
            print(' |', end='')
        print()
        print('   |   |   |   |')
        print('   +---+---+---+')
    print()

def select_position_wisely(board, move):
    choice = [random.randint(0, 2), random.randint(0, 2)]
    while board[choice[0]][choice[1]] != '.':
        choice = [random.randint(0, 2), random.randint(0, 2)]
    return chr(ord('1') + choice[0]) + chr(ord('A') + choice[1])

conditions = []
for i in range(3):
    conditions.append([(i, 0), (i, 1), (i, 2)])
    conditions.append([(0, i), (1, i), (2, i)])
conditions.append([(0, 0), (1, 1), (2, 2)])
conditions.append([(0, 2), (1, 1), (2, 0)])

def select_position_more_wisely(board, move):
    for c in random.sample(conditions, len(conditions)):
        if board[c[0][0]][c[0][1]] == move and board[c[1][0]][c[1][1]] == board[c[0][0]][c[0][1]] and board[c[2][0]][c[2][1]] == '.':
            return chr(ord('1') + c[2][0]) + chr(ord('A') + c[2][1])
        if board[c[0][0]][c[0][1]] == move and board[c[2][0]][c[2][1]] == board[c[0][0]][c[0][1]] and board[c[1][0]][c[1][1]] == '.':
            return chr(ord('1') + c[1][0]) + chr(ord('A') + c[1][1])
        if board[c[1][0]][c[1][1]] == move and board[c[2][0]][c[2][1]] == board[c[1][0]][c[1][1]] and board[c[0][0]][c[0][1]] == '.':
            return chr(ord('1') + c[0][0]) + chr(ord('A') + c[0][1])
    for c in random.sample(conditions, len(conditions)):
        if board[c[0][0]][c[0][1]] != '.' and board[c[1][0]][c[1][1]] == board[c[0][0]][c[0][1]] and board[c[2][0]][c[2][1]] == '.':
            return chr(ord('1') + c[2][0]) + chr(ord('A') + c[2][1])
        if board[c[0][0]][c[0][1]] != '.' and board[c[2][0]][c[2][1]] == board[c[0][0]][c[0][1]] and board[c[1][0]][c[1][1]] == '.':
            return chr(ord('1') + c[1][0]) + chr(ord('A') + c[1][1])
        if board[c[1][0]][c[1][1]] != '.' and board[c[2][0]][c[2][1]] == board[c[1][0]][c[1][1]] and board[c[0][0]][c[0][1]] == '.':
            return chr(ord('1') + c[0][0]) + chr(ord('A') + c[0][1])
    return select_position_wisely(board, move)
        

def select_position_much_more_wisely(board, turns):
    def minimax(board, turns):
        if turns % 2 == 0:
            best = [-1, -1, -9]
            win = -1
            move = 'X'
        else:
            best = [-1, -1, 9]
            win = 1
            move = 'O'
        for i in range(3):
            if (board[i][0] != '.' and board[i][0] == board[i][1] and board[i][1] == board[i][2]) or (board[0][i] != '.' and board[0][i] == board[1][i] and board[1][i] == board[2][i]):
                return [-1, -1, win]
        if (board[0][0] != '.' and board[0][0] == board[1][1] and board[1][1] == board[2][2]) or (board[2][0] != '.' and board[2][0] == board[1][1] and board[1][1] == board[0][2]):
            return [-1, -1, win]
        if turns == 9:
            return [-1, -1, 0]
        for x in range(3):
            for y in range(3):
                if board[x][y] != '.':
                    continue
                board[x][y] = move
                score = minimax(board, turns + 1)
                board[x][y] = '.'
                score[0] = x
                score[1] = y
                if turns % 2 == 0:
                    if score[2] > best[2]:
                        best = score
                    if score[2] == best[2] and random.randint(0, 2) > 1:
                        best = score
                else:
                    if score[2] < best[2]:
                        best = score
                    if score[2] == best[2] and random.randint(0, 2) > 1:
                        best = score
        return best
    choice = minimax(board, turns)
    return chr(ord('1') + choice[0]) + chr(ord('A') + choice[1])

mode = 1
difficulties = [2, 2]

while True:
    board = [
        ['.', '.', '.'],
        ['.', '.', '.'],
        ['.', '.', '.']
    ]
    turns = 0
    print()
    print('Tic Tac Toe')
    print('===========')
    print()
    while True:
        print("""Game mode:
    1. Human vs Human
    2. Human vs AI
    3. AI vs AI
    4. Exit
""")
        mode = input('Please select game mode (Default: ' + str(mode) + '): ') or str(mode)
        if mode == '1':
            players = ['human', 'human']
            break
        elif mode == '2':
            difficulty = input('Please select AI difficulty (1-3, Default: ' + str(difficulties[0]) + '): ') or str(difficulties[0])
            if random.randint(0, 1) == 0:
                players = ['human', 'ai']
                difficulties[1] = int(difficulty)
            else:
                players = ['ai', 'human']
                difficulties[0] = int(difficulty)
            break
        elif mode == '3':
            players = ['ai', 'ai']
            difficulties[0] = int(input('Please select AI difficulty for player 1 (1-3, Default: ' + str(difficulties[0]) + '): ') or difficulties[0])
            difficulties[1] = int(input('Please select AI difficulty for player 2 (1-3, Default: ' + str(difficulties[1]) + '): ') or difficulties[1])
            break
        elif mode == '4':
            print('Bye! ')
            exit()
        else:
            print('ERROR: Invalid mode number! ')
    while True:
        print_board(board)
        current_player = turns % 2
        if current_player == 0:
            move = 'X'
        else:
            move = 'O'
        while True:
            print('Player ' + str(current_player) + ' (' + players[current_player] + ') selects position...')
            if players[current_player] == 'human':
                coordinate_string = input('Where? (e.g. "1A") ')
            else:
                if difficulties[current_player] == 1:
                    coordinate_string = select_position_wisely(board, move)
                elif difficulties[current_player] == 2:
                    coordinate_string = select_position_more_wisely(board, turns)
                else:
                    coordinate_string = select_position_much_more_wisely(board, turns)
            print('Player ' + str(current_player) + ' selects ' + coordinate_string + '.')
            if not re.match("^[123][ABC]$", coordinate_string):
                print('ERROR: Invalid input! ')
                continue
            coordinate = [
                ord(coordinate_string[0]) - ord('1'),
                ord(coordinate_string[1]) - ord('A'),
            ]
            if board[coordinate[0]][coordinate[1]] != '.':
                print('ERROR: ' + coordinate_string + ' is not empty! ')
                continue
            break
        board[coordinate[0]][coordinate[1]] = move
        turns += 1
        win = -1
        if (board[coordinate[0]][0] == board[coordinate[0]][1] and board[coordinate[0]][1] == board[coordinate[0]][2]) or (board[0][coordinate[1]] == board[1][coordinate[1]] and board[1][coordinate[1]] == board[2][coordinate[1]]):
            win = current_player
        if coordinate[0] == coordinate[1]:
            if board[0][0] == board[1][1] and board[1][1] == board[2][2]:
                win = current_player
        if coordinate[0] + coordinate[1] == 2:
            if board[2][0] == board[1][1] and board[1][1] == board[0][2]:
                win = current_player
        if win != -1:
            print_board(board)
            print('Player ' + str(current_player) + ' wins! ')
            break
        if turns == 9:
            print_board(board)
            print('Match draw! ')
            break



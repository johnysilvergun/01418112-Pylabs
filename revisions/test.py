players = {"beoe" : {"level" : 13 , "xp" : 2134},
           "taney" : {"level" : 34 , "xp" : 3459},
           "will" : {"level" : 0 , "xp" : 324},
           "samsons" : {"level" : 22 , "xp" : 0},}

leader_board = {}
for name in players :
    leader_board[players[name]["xp"]] = name

print(leader_board)
scoresort = list(leader_board.keys())
scoresort.sort(reverse=True)
print(scoresort)


for exp in scoresort :
    print(f"player {leader_board[exp]} is level : {players[leader_board[exp]]["level"] } with {players[leader_board[exp]]["xp"]} XP")

print(f"{leader_board[scoresort[0]]} is the winner")
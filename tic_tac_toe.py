run=True
board={1:"1",2:"2",3:"3",4:"4",5:"5",6:"6",7:"7",8:"8",9:"9"}
def draw_board():
    print(f"{board[1]} | {board[2]} | {board[3]}")
    print(f"{board[4]} | {board[5]} | {board[6]}")
    print(f"{board[7]} | {board[8]} | {board[9]}")


def check_win():
    global run
    if(board[1]==board[2]==board[3] or board[4]==board[5]==board[6] or board[7]==board[8]==board[9] or board[1]==board[5]==board[9] or board[7]==board[5]==board[3]):
        print(f"{board[1]} is the winner")
        run =False




while run:
    draw_board()
    key=int(input("X turn: Enter the position:"))
    board[key]="x"
    draw_board()
    check_win()
    key=int(input("O turn: Enter the position:"))
    board[key]="o"
    check_win()
    

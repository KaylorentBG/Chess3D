import pygame as pg
import sys
import math
sys.path.append("../extern")
screen = pg.display.set_mode((1366, 768))
class chessboard_game():

    removed_indexes=[]
    type_of_sound =0
    color = [((118,150,86),(238,238,210)),((102,0,0),(0,68,116)),((40, 46, 59),(101, 121, 140)),((139, 69,19 ),(210, 180, 140)),
             ((91, 58, 41),(232, 203, 160))]
    black_king_pos = pg.Vector2(4,0)
    white_king_pos = pg.Vector2(4,7)
    table={}
    table[0,0] = ("Rook", "0", "B")
    table[1,0] = ("Knight", "1", "B")
    table[2,0] = ("Bishop", "2", "B")
    table[3,0] = ("Queen", "3", "B")
    table[4,0] = ("King", "4", "B")
    table[5,0] = ("Bishop", "5", "B")
    table[6,0] = ("Knight", "6", "B")
    table[7,0] = ("Rook", "7", "B")

    # Black pawns (originally row 1)
    table[0,1] = ("Pawn", "8", "B")
    table[1,1] = ("Pawn", "9", "B")
    table[2,1] = ("Pawn", "10", "B")
    table[3,1] = ("Pawn", "11", "B")
    table[4,1] = ("Pawn", "12", "B")
    table[5,1] = ("Pawn", "13", "B")
    table[6,1] = ("Pawn", "14", "B")
    table[7,1] = ("Pawn", "15", "B")

    # White pawns (originally row 6)
    table[0,6] = ("Pawn", "16", "W")
    table[1,6] = ("Pawn", "17", "W")
    table[2,6] = ("Pawn", "18", "W")
    table[3,6] = ("Pawn", "19", "W")
    table[4,6] = ("Pawn", "20", "W")
    table[5,6] = ("Pawn", "21", "W")
    table[6,6] = ("Pawn", "22", "W")
    table[7,6] = ("Pawn", "23", "W")

    # White pieces (originally row 7)
    table[0,7] = ("Rook", "24", "W")
    table[1,7] = ("Knight", "25", "W")
    table[2,7] = ("Bishop", "26", "W")
    table[3,7] = ("Queen", "27", "W")
    table[4,7] = ("King", "28", "W")
    table[5,7] = ("Bishop", "29", "W")
    table[6,7] = ("Knight", "30", "W")
    table[7,7] = ("Rook", "31", "W")

    pawn_status = None
    king_moves = [[True for _ in range(8)] for _ in range(8)]

    curr_moves =[[]]* 32

    @staticmethod #making the method statis so no need of object
    def print_board(screen,colorThis) -> None: #printing the board without returning 
         for i in range(0,8):
        
            for j in range(0,8):
                width = screen.get_width()/2- 320 + i *80
                height= screen.get_height()/2- 320+ j*80
       
                squere = pg.Vector2(width,height)
                r1= pg.Rect(squere.x,squere.y,80,80)
                pg.draw.rect(screen,chessboard_game.color[colorThis][(i+j)%2],r1 )

    @staticmethod
    def change_position_by_type(mouse_pos,mouse_pos2, piece,index , current_player,flip):

        
        mouse_box_x_old = math.floor((mouse_pos2[0]-364)/80)
        mouse_box_y_old = math.floor((mouse_pos2[1]-64)/80)

        type_of_piece = piece

       

        mouse_box_x_new = math.floor((mouse_pos[0]-364)/80)
        mouse_box_y_new = math.floor((mouse_pos[1]-64)/80)
        if flip:
            mouse_box_x_old = 7-mouse_box_x_old
            mouse_box_y_old = 7-mouse_box_y_old

            mouse_box_x_new= 7-mouse_box_x_new 
            mouse_box_y_new = 7-mouse_box_y_new
            
        
        player_pos = pg.Vector2(mouse_box_x_old,mouse_box_y_old)
      

        if(mouse_box_x_new>=0 and mouse_box_x_new <=7 and mouse_box_y_new>=0 and mouse_box_y_new<=7):
                  
            if type_of_piece=="King":
                for item in chessboard_game.curr_moves[index]:
                    if item != [] and item[0]==mouse_box_x_new and item[1]==mouse_box_y_new and chessboard_game.king_moves[int(item[0])][int(item[1])] == True:
                            
                            if(chessboard_game.pinned_piece(mouse_box_x_old,mouse_box_y_old,mouse_box_x_new,mouse_box_y_new,current_player,type_of_piece)):
                                
                                chessboard_game.change_position(mouse_box_x_old,mouse_box_y_old,mouse_box_x_new,mouse_box_y_new,type_of_piece)
                                if(current_player=="B"):
                                    chessboard_game.black_king_pos = pg.Vector2(mouse_box_x_new,mouse_box_y_new)
                                else :
                                    chessboard_game.white_king_pos = pg.Vector2(mouse_box_x_new,mouse_box_y_new)

                                return True
            if type_of_piece=="Pawn":
                for item in chessboard_game.curr_moves[index]:
                    if item != [] and item[0]==mouse_box_x_new and item[1]==mouse_box_y_new:
                            if(chessboard_game.pinned_piece(mouse_box_x_old,mouse_box_y_old,mouse_box_x_new,mouse_box_y_new,current_player,type_of_piece)):
                                if(item[1]-2==mouse_box_y_old or item[1]+2 ==mouse_box_y_old):
                                    chessboard_game.pawn_status=(item[0],item[1])
                                chessboard_game.change_position(mouse_box_x_old,mouse_box_y_old,mouse_box_x_new,mouse_box_y_new,type_of_piece)
                                return True
            else:
                for item in chessboard_game.curr_moves[index]:
                    if item != [] and item[0]==mouse_box_x_new and item[1]==mouse_box_y_new:
                            if(chessboard_game.pinned_piece(mouse_box_x_old,mouse_box_y_old,mouse_box_x_new,mouse_box_y_new,current_player,type_of_piece)):
                                chessboard_game.change_position(mouse_box_x_old,mouse_box_y_old,mouse_box_x_new,mouse_box_y_new,type_of_piece)
                                return True
        return False

    @staticmethod
    def change_position(mouse_box_x_old,mouse_box_y_old,mouse_box_x_new,mouse_box_y_new,type_of_piece):

        special_index = chessboard_game.table[(mouse_box_x_old,mouse_box_y_old)][1]
        color = chessboard_game.table[(mouse_box_x_old,mouse_box_y_old)][2]
        if(chessboard_game.table[(mouse_box_x_new,mouse_box_y_new)][2]!="N"):
            chessboard_game.removed_indexes.append  (chessboard_game.table[mouse_box_x_new,mouse_box_y_new][1])
            chessboard_game.type_of_sound=1
            

       
        chessboard_game.table[(mouse_box_x_old,mouse_box_y_old)]=("None","-1","N")
        chessboard_game.table[(mouse_box_x_new,mouse_box_y_new)]=(type_of_piece,special_index,color)
                        
        return pg.Vector2(mouse_box_x_new* 80 + 364 +15 , mouse_box_y_new *80 +64 +15 ) # calculates new position of pie

    @staticmethod
    def calculate_moves(current_player):
     
       for i in range(8):
            for j in range(8):
                if chessboard_game.table[i,j][1] != "-1":
                    idx = int(chessboard_game.table[i,j][1])
                    piece = chessboard_game.table[i,j][0]
                    color = chessboard_game.table[i,j][2]
                    difference = (current_player==chessboard_game.table[i,j][2])

                    if piece =="Rook":
                        chessboard_game.curr_moves[idx] = chessboard_game.rook_movement((i,j),difference)
                    if piece=="Bishop":
                        chessboard_game.curr_moves[idx]= chessboard_game.bishop_movement((i,j),difference)
                    if piece=="Queen":
                        chessboard_game.curr_moves[idx]=chessboard_game.queen_movement((i,j),difference)
                    if piece=="King":
                         chessboard_game.curr_moves[idx]=chessboard_game.king_movement((i,j),difference) # type: ignore
                    if piece=="Knight":
                        chessboard_game.curr_moves[idx]=chessboard_game.knight_movement((i,j),difference)
                    if piece=="Pawn":
                        chessboard_game.curr_moves[idx]=chessboard_game.pawn_movement((i,j),difference,color) # type: ignore
                                                   
    @staticmethod 
    def rook_movement(curr_poss,difference):    
        x = curr_poss[0]
        y = curr_poss[1]
        possible_moves = [[]]

        for row in range(1, 8):
            if y - row >= 0:
                if chessboard_game.table[(x, y - row)][0] == "None":
                    possible_moves.append((x, y - row)) # type: ignore
                elif chessboard_game.table[(x, y)][2] != chessboard_game.table[(x, y - row)][2]:
                    possible_moves.append((x, y - row)) # type: ignore
                    break
                else:
                    break

        for row in range(1, 8):
            if y + row <= 7:
                if chessboard_game.table[(x, y + row)][0] == "None":
                    possible_moves.append((x, y + row)) # type: ignore
                elif chessboard_game.table[(x, y)][2] != chessboard_game.table[(x, y + row)][2]:
                    possible_moves.append((x, y + row)) # type: ignore
                    break
                else:
                    break

        for coll in range(1, 8):
            if x - coll >= 0:
                if chessboard_game.table[(x - coll, y)][0] == "None":
                    possible_moves.append((x - coll, y)) # type: ignore
                elif chessboard_game.table[(x, y)][2] != chessboard_game.table[(x - coll, y)][2]:
                    possible_moves.append((x - coll, y)) # type: ignore
                    break
                else:
                    break

        for coll in range(1, 8):
            if x + coll <= 7:
                if chessboard_game.table[(x + coll, y)][0] == "None":
                    possible_moves.append((x + coll, y)) # type: ignore
                elif chessboard_game.table[(x, y)][2] != chessboard_game.table[(x + coll, y)][2]:
                    possible_moves.append((x + coll, y)) # type: ignore
                    break
                else:
                    break

        for item in possible_moves:
            #print(len(item))
            if(len(item)==2 and difference==False):
                #print (difference)
                chessboard_game.king_moves[item[0]][item[1]] = False

        return possible_moves   


    @staticmethod 
    def bishop_movement(curr_poss , difference):  
        x = curr_poss[0]
        y = curr_poss[1]
        possible_moves = [[]]

        for rowc in range(1, 8):  # Diagonal
            if x - rowc >= 0 and y - rowc >= 0:
                if chessboard_game.table[(x - rowc, y - rowc)][0] == "None": 
                    possible_moves.append((x - rowc, y - rowc)) # type: ignore
                elif chessboard_game.table[(x, y)][2] != chessboard_game.table[(x - rowc, y - rowc)][2]:
                    possible_moves.append((x - rowc, y - rowc)) # type: ignore
                    break
                else:
                    break

        for rowc in range(1, 8):  # Diagonal
            if x + rowc <= 7 and y + rowc <= 7:
                if chessboard_game.table[(x + rowc, y + rowc)][0] == "None": 
                    possible_moves.append((x + rowc, y + rowc)) # type: ignore
                elif chessboard_game.table[(x, y)][2] != chessboard_game.table[(x + rowc, y + rowc)][2]:
                    possible_moves.append((x + rowc, y + rowc)) # type: ignore
                    break
                else:
                    break

        for rowc in range(1, 8):  # Diagonal
            if x - rowc >= 0 and y + rowc <= 7:
                if chessboard_game.table[(x - rowc, y + rowc)][0] == "None": 
                    possible_moves.append((x - rowc, y + rowc)) # type: ignore
                elif chessboard_game.table[(x, y)][2] != chessboard_game.table[(x - rowc, y + rowc)][2]:
                    possible_moves.append((x - rowc, y + rowc)) # type: ignore
                    break
                else:
                    break

        for rowc in range(1, 8):  # Diagonal
            if x + rowc <= 7 and y - rowc >= 0:
                if chessboard_game.table[(x + rowc, y - rowc)][0] == "None": 
                    possible_moves.append((x + rowc, y - rowc)) # type: ignore
                elif chessboard_game.table[(x, y)][2] != chessboard_game.table[(x + rowc, y - rowc)][2]:
                    possible_moves.append((x + rowc, y - rowc)) # type: ignore
                    break
                else:
                    break
        for item in possible_moves:
            if(len(item)==2 and difference==False):
                chessboard_game.king_moves[item[0]][item[1]] =False

        return possible_moves   
    
    @staticmethod 
    def queen_movement(curr_poss,difference):  

        x=curr_poss[0]
        y=curr_poss[1]
        possible_moves = [[]]

        for rowc in range(1,8):   # Diagonal
            if x-rowc>=0 and y-rowc>=0:
                if chessboard_game.table[(x-rowc,y-rowc)][0] == "None": 
                    possible_moves.append((x-rowc,y-rowc)) # type: ignore
                elif chessboard_game.table[(x,y)][2] != chessboard_game.table[(x-rowc,y-rowc)][2]:
                    possible_moves.append((x-rowc,y-rowc)) # type: ignore
                    break
                else:
                    break

        for rowc in range(1,8):   # Diagonal
            if x+rowc<=7 and y+rowc<=7:
                if chessboard_game.table[(x+rowc,y+rowc)][0] == "None": 
                    possible_moves.append((x+rowc,y+rowc)) # type: ignore
                elif chessboard_game.table[(x,y)][2] != chessboard_game.table[(x+rowc,y+rowc)][2]:
                    possible_moves.append((x+rowc,y+rowc)) # type: ignore
                    break
                else:
                    break
                
        for rowc in range(1,8):   # Diagonal
            if x-rowc>=0 and y+rowc<=7:
                if chessboard_game.table[(x-rowc,y+rowc)][0] == "None": 
                    possible_moves.append((x-rowc,y+rowc)) # type: ignore
                elif chessboard_game.table[(x,y)][2] != chessboard_game.table[(x-rowc,y+rowc)][2]:
                    possible_moves.append((x-rowc,y+rowc)) # type: ignore
                    break
                else:
                    break

        for rowc in range(1,8):   # Diagonal
            if x+rowc<=7 and y-rowc>=0:
                if chessboard_game.table[(x+rowc,y-rowc)][0] == "None": 
                    possible_moves.append((x+rowc,y-rowc)) # type: ignore
                elif chessboard_game.table[(x,y)][2] != chessboard_game.table[(x+rowc,y-rowc)][2]:
                    possible_moves.append((x+rowc,y-rowc)) # type: ignore
                    break
                else:
                    break

        for row in range(1,8):
            if y - row >=0:
                if chessboard_game.table[(x,y-row)][0] == "None":
                    possible_moves.append((x,y-row)) # type: ignore
                elif chessboard_game.table[(x,y)][2] != chessboard_game.table[(x,y-row)][2]:
                    possible_moves.append((x,y-row)) # type: ignore
                    break
                else:
                    break

        for row in range(1,8):
            if y + row <=7:
                if chessboard_game.table[(x,y+row)][0] == "None":
                    possible_moves.append((x,y+row)) # type: ignore
                elif chessboard_game.table[(x,y)][2] != chessboard_game.table[(x,y+row)][2]:
                    possible_moves.append((x,y+row)) # type: ignore
                    break
                else:
                    break

        for coll in range(1,8):
            if x - coll >=0:
                if chessboard_game.table[(x-coll,y)][0] == "None":
                    possible_moves.append((x-coll,y)) # type: ignore
                elif chessboard_game.table[(x,y)][2] != chessboard_game.table[(x-coll,y)][2]:
                    possible_moves.append((x-coll,y)) # type: ignore
                    break
                else:
                    break

        for coll in range(1,8):
            if x + coll <=7:
                if chessboard_game.table[(x+coll,y)][0] == "None":
                    possible_moves.append((x+coll,y)) # type: ignore
                elif chessboard_game.table[(x,y)][2] != chessboard_game.table[(x+coll,y)][2]:
                    possible_moves.append((x+coll,y)) # type: ignore
                    break
                else:
                    break

        for item in possible_moves:
            if(len(item)==2 and difference==False):
                #print (difference)
                chessboard_game.king_moves[item[0]][item[1]] = False

        return possible_moves

    @staticmethod 
    
    def knight_movement(curr_poss,difference):  

        x=curr_poss[0]
        y=curr_poss[1]
        possible_moves = [[]]

        directions = (pg.Vector2(2,1),pg.Vector2(1,2), pg.Vector2(-1,2),pg.Vector2(2,-1),pg.Vector2(-2,1),pg.Vector2(1,-2),pg.Vector2(-1,-2),pg.Vector2(-2,-1))
        for row,coll  in directions:
            if y + coll <=7 and y+coll >=0 and x+row<=7 and x+row>=0:
                if chessboard_game.table[x+row,y+coll][0]=="None":
                    possible_moves.append((x+row,y+coll)) # type: ignore
                elif chessboard_game.table[(x,y)][2] != chessboard_game.table[(x+row,y+coll)][2]:
                    possible_moves.append((x+row,y+coll)) # type: ignore

        for item in possible_moves:
            if(len(item)==2 and difference==False):
                chessboard_game.king_moves[int(item[0])][int(item[1])] = False

        return possible_moves
    
    def pawn_movement(curr_poss,difference,color):   # type: ignore

        x=curr_poss[0] # type: ignore
        y=curr_poss[1] # type: ignore
        possible_moves = [[]]
        possible_captures=[]

        if color=="W":
            
           
            if(x+1<=7 and chessboard_game.pawn_status==(x+1,y) and  chessboard_game.table[(x,y)][2] != chessboard_game.table[(x+1,y)][2] and  chessboard_game.table[(x+1,y)][2] != "N"):
             
                possible_moves.append((x+1,y))
            if(x-1>=0 and chessboard_game.pawn_status==(x-1,y) and  chessboard_game.table[(x,y)][2] != chessboard_game.table[(x-1,y)][2] and  chessboard_game.table[(x-1,y)][2] != "N"):
                possible_moves.append((x-1,y))
            if(x!=0 and y!=0):
                possible_captures.append((x-1,y-1))
            if(x!=7 and y!=0):
                possible_captures.append((x+1,y-1))
            if y==6:
                if chessboard_game.table[x,y-1][0]=="None" and chessboard_game.table[x,y-2][0]=="None":
                    possible_moves.append((x,y-2)) # type: ignore

            if y-1 >=0 and x >=0:

                if chessboard_game.table[x,y-1][0]=="None":
                    possible_moves.append((x,y-1)) # type: ignore

            if x!= 0 and y!=0 and chessboard_game.table[(x,y)][2] != chessboard_game.table[(x-1,y-1)][2] and  chessboard_game.table[(x-1,y-1)][2] != "N":
                
                possible_moves.append((x-1,y-1)) # type: ignore

            if x!= 7  and y!=0 and chessboard_game.table[(x,y)][2] != chessboard_game.table[(x+1,y-1)][2] and chessboard_game.table[(x+1,y-1)][2] != "N":
                
                possible_moves.append((x+1,y-1)) # type: ignore

            for item in possible_captures:
                if(len(item)==2 and difference==False):
                    chessboard_game.king_moves[int(item[0])][int(item[1])] = False
                    
        else:
            if(x!=0 and y!=7):
                possible_captures.append((x-1,y+1))
            if(x!=7 and y!=7):
                possible_captures.append((x+1,y+1))
            if y==1:
                if chessboard_game.table[x,y+1][0]=="None" and chessboard_game.table[x,y+2][0]=="None":
                    possible_moves.append((x,y+2)) # type: ignore
            if y+1 <=7 and x >=0 and x<=7:

                if chessboard_game.table[x,y+1][0]=="None":
                    possible_moves.append((x,y+1)) # type: ignore

            if x!= 0 and y!=7 and chessboard_game.table[(x,y)][2] != chessboard_game.table[(x-1,y+1)][2] and  chessboard_game.table[(x-1,y+1)][2] != "N":
                
                possible_moves.append((x-1,y+1)) # type: ignore

            if x!= 7 and y!=7 and chessboard_game.table[(x,y)][2] != chessboard_game.table[(x+1,y+1)][2] and chessboard_game.table[(x+1,y+1)][2] != "N":
                
                possible_moves.append((x+1,y+1)) # type: ignore

            for item in possible_captures:
                if(len(item)==2 and difference==False):
                    chessboard_game.king_moves[int(item[0])][int(item[1])] = False
        return possible_moves
    
    def king_movement(curr_poss,difference):   # type: ignore

        x=curr_poss[0] # type: ignore
        y=curr_poss[1] # type: ignore
        possible_moves = [[]]

          
        directions = (pg.Vector2(-1,1),pg.Vector2(0,1), pg.Vector2(1,1),pg.Vector2(1,0),pg.Vector2(1,-1),pg.Vector2(0,-1),pg.Vector2(-1,-1),pg.Vector2(-1,0))                
        for row,coll  in directions:
            if y + coll <=7 and y+coll >=0 and x+row<=7 and x+row>=0:
                if chessboard_game.table[x+row,y+coll][0]=="None":
                    possible_moves.append((x+row,y+coll)) # type: ignore
                elif chessboard_game.table[(x,y)][2] != chessboard_game.table[(x+row,y+coll)][2]:
                    possible_moves.append((x+row,y+coll)) # type: ignore

        for item in possible_moves:
            if(len(item)==2 and difference==False):
                chessboard_game.king_moves[int(item[0])][int(item[1])] = False

        return possible_moves
    
    @staticmethod
    def pinned_piece(mouse_box_x_old,mouse_box_y_old ,mouse_box_x_new,mouse_box_y_new,current_player,piece):
        
        temp =chessboard_game.table[mouse_box_x_old,mouse_box_y_old]
        temp1=chessboard_game.table[mouse_box_x_new,mouse_box_y_new]

        if(piece=="King"):
            if(current_player=="B"):
                chessboard_game.black_king_pos = pg.Vector2(mouse_box_x_new,mouse_box_y_new)
            else :
                chessboard_game.white_king_pos = pg.Vector2(mouse_box_x_new,mouse_box_y_new)

        resolution = None

        chessboard_game.table[mouse_box_x_old,mouse_box_y_old]=("None","-1","N")
        chessboard_game.table[mouse_box_x_new,mouse_box_y_new]=temp
        chessboard_game.king_moves = [[True for _ in range(8)] for _ in range(8)]
        chessboard_game.calculate_moves(current_player)
        x=None
        y=None

        if current_player == "W":
            x=chessboard_game.white_king_pos.x
            y = chessboard_game.white_king_pos.y
        else:
            x=chessboard_game.black_king_pos.x
            y = chessboard_game.black_king_pos.y

        if chessboard_game.king_moves [int(x)][int(y)]==False:
            resolution= False
        else:
            resolution= True

        chessboard_game.table[mouse_box_x_old,mouse_box_y_old]=temp
        chessboard_game.table[mouse_box_x_new,mouse_box_y_new]=temp1
        chessboard_game.king_moves = [[True for _ in range(8)] for _ in range(8)]
        chessboard_game.calculate_moves(current_player)

        if(piece=="King"):
            if(current_player=="B"):
                chessboard_game.black_king_pos = pg.Vector2(mouse_box_x_old,mouse_box_y_old)
            else :
                chessboard_game.white_king_pos = pg.Vector2(mouse_box_x_old,mouse_box_y_old)

        return resolution
    
    @staticmethod
    def checkmate(mouse_pos, piece,index , current_player):
        mouse_box_x_old =  mouse_pos.x
        mouse_box_y_old = mouse_pos.y
        type_of_piece = piece
       
       

        if(mouse_box_x_old>=0 and mouse_box_x_old <=7):
                    
            if type_of_piece=="King":
                for item in chessboard_game.curr_moves[index]:
                    if item != []  and chessboard_game.king_moves[int(item[0])][int(item[1])] == True:
                            if(chessboard_game.pinned_piece(mouse_box_x_old,mouse_box_y_old,item[0],item[1], current_player,type_of_piece)): 
                                return True
            else:
                for item in chessboard_game.curr_moves[index]:
                    if item != [] :
                            if(chessboard_game.pinned_piece(mouse_box_x_old,mouse_box_y_old,item[0],item[1], current_player,type_of_piece)):
                                return True
        return False

    @staticmethod
    def initialising_game():
        for i in range(0,8):
        
            for j in range(0,8):

                key=(i,j) #creating a key for dictionary
                if(key not in chessboard_game.table.keys()):
                     chessboard_game.table[key]=("None","-1","N")

    @staticmethod
    def flip_board():
         for i in range(8):
            for j in range(8):
                if chessboard_game.table[i,j][1] != "-1":
                    idx = int(chessboard_game.table[i,j][1])
                    piece = chessboard_game.table[i,j][0]

   

               
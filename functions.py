import pygame as pg
import sys
import math

sys.path.append("../extern")

def check_box(mouse_pos,table,board_flip):
    mouse_box_x = math.floor((mouse_pos[0]-364)/80)
    mouse_box_y = math.floor((mouse_pos[1]-64)/80)

    if(board_flip):
        mouse_box_x = 7- mouse_box_x
        mouse_box_y =7 - mouse_box_y
    

    if(mouse_box_x>=0 and mouse_box_x <=7 and mouse_box_y>=0 and mouse_box_y<=7):
        
        return table[(mouse_box_x,mouse_box_y)],True#return type_of_piece special_index
    return [-1,-1],False

def cordinates(x_cord,y_cord,type):

    mouse_box_y=0
    mouse_box_x = math.floor(x_cord * 80 + 364 + 40)  # x offset is same for all

    if type == "Pawn":
        mouse_box_y = math.floor(y_cord * 80 + 64 +20)     # smallest piece, sits directly
    elif type == "Knight":
        mouse_box_y = math.floor(y_cord * 80 + 64 + 20)    # slightly taller
    elif type == "Bishop":
        mouse_box_y = math.floor(y_cord * 80 + 64 + 20)    # taller than Knight
    elif type == "Rook":
        mouse_box_y = math.floor(y_cord * 80 + 64 + 20)    # medium, not too high
    elif type == "Queen":
        mouse_box_y = math.floor(y_cord * 80 + 64 + 20)    # tallest piece
    elif type == "King":
        mouse_box_y = math.floor(y_cord * 80 + 64 + 20)    # tallest piece, same as Queen

    return pg.Vector2(mouse_box_x,mouse_box_y) # type: ignore

def box(mouse_pos):
    mouse_box_x = math.floor((mouse_pos[0]-364)/80)
    mouse_box_y = math.floor((mouse_pos[1]-64)/80)
        
    return pg.Vector2(mouse_box_x,mouse_box_y)
    
    



import pygame as pg

from chessboard import chessboard_game
from images_rendering import pawn ,knight,king,queen,bishop,rook
from functions import check_box, cordinates,box
import math
# pygame setupBTN_SHADOW = (30, 30, 30)
BTN_BODY   = (110, 86, 56)   # warm brown
BTN_BORDER = (160, 130, 90)
BTN_SHADOW = (70, 52, 30)
TEXT_COLOR = (245, 235, 220)
mate_timer_started = False
pg.init() # Start things
pg.mixer.pre_init(44100, -16, 2, 512)
screen = pg.display.set_mode((1366, 768)) #resolution
clock = pg.time.Clock()
running = True

move_sound = pg.mixer.Sound("audio/move-self.mp3")
capture_sound = pg.mixer.Sound("audio/capture.mp3")
#proper dimension
width = screen.get_width()/2-320 
height= screen.get_height()/2-320 

circle_surf = pg.Surface((200, 200), pg.SRCALPHA)
font = pg.font.Font(None, 25)  # None = default font
win_font = pg.font.Font(None, 500)  # None = default font
text_surface = font.render("Switch Theme", True, (255, 255, 255))
text_win =font.render("END OF GAME", True, (255, 255, 255))
color_of_board=0
B="B"
W="W"
test= [None,] * 32
test = [
    # Black pieces (row 0)
    rook(B), knight(B), bishop(B), queen(B), king(B), bishop(B), knight(B), rook(B),

    # Black pawns (row 1)
    pawn(B), pawn(B), pawn(B), pawn(B), pawn(B), pawn(B), pawn(B), pawn(B),

    # White pawns (row 6)
    pawn(W), pawn(W), pawn(W), pawn(W), pawn(W), pawn(W), pawn(W), pawn(W),

    # White pieces (row 7)
    rook(W), knight(W), bishop(W), queen(W), king(W), bishop(W), knight(W), rook(W)
]

print(screen.get_height(),screen.get_width())

screen.fill("white")       
chessboard_game.initialising_game()
#important for mouse
clicked = False # determinates has the user clicked or not 
old_mouse_pos = None # remembers previous clicked position
mouse_pos = None # current click postion


type_of_piece=None # Pawn,Knight etc
old_special_index=None # Index of this particular piece (diffrentiate pawn from knight)

prv_color=None # 
playing_start=False
current_player ="W" # Current color of the player
need_redraw=True #No nead for update every frame
board_flip=False #check how the board should look 
while running:
   
    # poll for events
    # pg.QUIT event means the user clicked X to close your window
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        if event.type==pg.MOUSEBUTTONUP and mouse_pos !=None and (mouse_pos[0]>=40 and mouse_pos[0]<=140 and mouse_pos[1]>=700 and mouse_pos[1]<=740):
            color_of_board = (color_of_board+1)%5
            need_redraw=True
        elif(event.type==pg.MOUSEBUTTONUP): # type: ignore
            state=None
            curr_box,state= check_box(mouse_pos,chessboard_game.table,board_flip) #check is the current box a piece or empty box
            current_piece= curr_box[0]
            special_index = int(curr_box[1])
            if(curr_box[0]!=-1):
                curr_color=curr_box[2]

            chessboard_game.king_moves = [[True for _ in range(8)] for _ in range(8)]
            chessboard_game.calculate_moves(current_player)
          
            if(state!=False):
                
                if(clicked == False and current_piece != "None" and curr_color == current_player): # if its not empty it activates a clicked phase
                    clicked = True
                    
                    old_mouse_pos= mouse_pos
                
                    type_of_piece = current_piece
                    old_special_index= special_index
                    prv_color=curr_color


                elif(clicked==True and (curr_color =="N" or curr_color!=prv_color )):  #now it check ,does the box it want to go is empty
                    
                    clicked=False
    
                    if chessboard_game.change_position_by_type(mouse_pos,old_mouse_pos,type_of_piece,old_special_index,current_player,board_flip) : # pass new pos , old , 
                        if chessboard_game.type_of_sound ==1:
                            capture_sound.play()
                            chessboard_game.type_of_sound =0
                        else: move_sound.play()
                        if current_player=="W": 
                            board_flip=True
                            current_player="B"
                        else:
                            current_player="W"
                            board_flip=False
                    

                    need_redraw=True

                    old_mouse_pos=None
                   
                    old_special_index=None
                    type_of_piece=None
                    playing_start=True

        elif event.type == pg.USEREVENT + 1:
                running = False  
    
    possible = True

    pg.event.get()

    mouse_pos=pg.mouse.get_pos()
    
    if(old_mouse_pos!=None):
        temp=box(old_mouse_pos)

        pg.draw.circle (screen,"gray",(temp.x*80+364 + 40,temp.y*80+64+40),35,3) # type: ignore
   
    if need_redraw:
        screen.fill("white")    
        possible=False
        if chessboard_game.removed_indexes:
            
            test[int(chessboard_game.removed_indexes[0])]=None
            chessboard_game.removed_indexes.pop()

        
        chessboard_game.print_board(screen,color_of_board)

        for i in range(8):
            for j in range(8):
                if board_flip:

                    draw_i = 7 - i
                    draw_j = 7 - j
                else:
                    draw_i = i
                    draw_j = j
                if chessboard_game.table[i,j][1] != "-1" :

                    idx = int(chessboard_game.table[i,j][1])
                    pos = cordinates(draw_i, draw_j, chessboard_game.table[i,j][0])
                    color= chessboard_game.table[i,j][2]
                    
                    if((j==0 or j==7) and chessboard_game.table[i,j][0]=="Pawn"):
                        
                        test[idx]=queen(color)
                        chessboard_game.table[i,j]=("Queen",str(idx),color)
                       
                    if(test[idx]!=None):
                        test[idx].update(pos)

   
        for i in range(8):
            for j in range(8):

                if board_flip:

                    draw_i = 7 - i
                    draw_j = 7 - j
                else:
                    draw_i = i
                    draw_j = j

                if chessboard_game.table[draw_i,draw_j][1] != "-1" and chessboard_game.table[draw_i,draw_j][2]==current_player :
                    

                    idx = int(chessboard_game.table[draw_i,draw_j][1])
                    piece = chessboard_game.table[draw_i,draw_j][0]
                    possible = (possible or chessboard_game.checkmate(pg.Vector2(draw_i,draw_j),piece,idx,current_player))
                    if possible : break
            if possible: break          

        allsprites = pg.sprite.LayeredUpdates(sprite for sprite in test if sprite is not None)  # type: ignore
        
        for sprite in allsprites:        
            allsprites.change_layer(sprite, sprite.rect.bottom)

        allsprites.draw(screen)

        need_redraw=False

    
    pg.display.flip()

    button_rect = pg.Rect(40, 700, 140, 40)
    shadow_rect = button_rect.move(3, 3)
    pg.draw.rect(screen, BTN_SHADOW, shadow_rect, border_radius=10)
    pg.draw.rect(screen, BTN_BODY, button_rect, border_radius=10)
    pg.draw.rect(screen, BTN_BORDER, button_rect, 2, border_radius=10)
  
    screen.blit(text_surface, (50, 715))
  
    
    if playing_start:
        if possible != True and not mate_timer_started:
            pg.time.set_timer(pg.USEREVENT + 1, 3000)
            mate_timer_started = True
    

pg.quit()

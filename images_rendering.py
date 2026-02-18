import pygame as pg
import sys
import os
from chessboard import chessboard_game
sys.path.append("../extern")

main_dir = os.path.split(os.path.abspath(__file__))[0]
data_dir = os.path.join(main_dir, "images")

class pawn(pg.sprite.Sprite):
    
    def __init__(self, color):
        pg.sprite.Sprite.__init__(self)
        if color == "B":
            self.image, self.rect = load_image_80_80("pawn_black.png", -1)
        else:
            self.image, self.rect = load_image_80_80("pawn_white.png", -1)

    def update(self, player_pos):
        self.rect = self.image.get_rect(center=player_pos)


class knight(pg.sprite.Sprite):
    def __init__(self, color):
        pg.sprite.Sprite.__init__(self)
        if color == "B":
            self.image, self.rect = load_image_80_80("knight_black.png", -1)
        else:
            self.image, self.rect = load_image_80_80("knight_white.png", -1)

    def update(self, player_pos):
        self.rect = self.image.get_rect(center=player_pos)


class king(pg.sprite.Sprite):
    def __init__(self, color):
        pg.sprite.Sprite.__init__(self)
        if color == "B":
            self.image, self.rect = load_image_80_80("king_black.png", -1)
        else:
            self.image, self.rect = load_image_80_80("king_white.png", -1)

    def update(self, player_pos):
        self.rect = self.image.get_rect(center=player_pos)


class queen(pg.sprite.Sprite):
    def __init__(self, color):
        pg.sprite.Sprite.__init__(self)
        if color == "B":
            self.image, self.rect = load_image_80_80("queen_black.png", -1)
        else:
            self.image, self.rect = load_image_80_80("queen_white.png", -1)

    def update(self, player_pos):
        self.rect = self.image.get_rect(center=player_pos)


class bishop(pg.sprite.Sprite):
    def __init__(self, color):
        pg.sprite.Sprite.__init__(self)
        if color == "B":
            self.image, self.rect = load_image_80_80("bishop_black.png", -1)
        else:
            self.image, self.rect = load_image_80_80("bishop_white.png", -1)

    def update(self, player_pos):
        self.rect = self.image.get_rect(center=player_pos)


class rook(pg.sprite.Sprite):
    def __init__(self, color):
        pg.sprite.Sprite.__init__(self)
        if color == "B":
            self.image, self.rect = load_image_80_80("rook_black.png", -1)
        else:
            self.image, self.rect = load_image_80_80("rook_white.png", -1)

    def update(self, player_pos):
        self.rect = self.image.get_rect(center=player_pos)

def load_image(name, colorkey=None, scale=1):
    fullname = os.path.join(data_dir, name)
    image = pg.image.load(fullname)

    size = image.get_size()
    
    size = (size[0]/2.56, size[1]/2.56 )
    image = pg.transform.scale(image, size)

    image = image.convert()
    if colorkey is not None:
        if colorkey == -1:
            colorkey = image.get_at((0, 0))
        image.set_colorkey(colorkey, pg.RLEACCEL)
    return image, image.get_rect()

def load_image_80_80(name, colorkey=None, scale=1):
    fullname = os.path.join(data_dir, name)
    image = pg.image.load(fullname)

    size = image.get_size()
    
    size = (size[0]*3, size[1]*3  )
    image = pg.transform.scale(image, size)

    image = image.convert()
    if colorkey is not None:
        if colorkey == -1:
            colorkey = image.get_at((0, 0))
        image.set_colorkey(colorkey, pg.RLEACCEL)
    return image, image.get_rect()
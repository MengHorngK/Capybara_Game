from pygame import mixer
from sprite import *

#sets the audio settings,font path and screen dimension
pygame.mixer.pre_init(44100, -16, 2, 512)
pygame.init()

#define font type
pixel_font = 'fonts/Pixel_game.otf'

#screen width/high
screen = pygame.display.set_mode((800, 600))

# set up the screen of the game
pygame.display.set_caption("Capybara Catching Game")
icon = pygame.image.load('images/capybara.png')
pygame.display.set_icon(icon)

#load image for sprites
def load_image(path, size):
    img = pygame.image.load(path).convert_alpha()
    return pygame.transform.scale(img, size)

#All images used for sprites
watermelon_img = load_image('images/watermelon.png',(60,60))
watermelons = [FallingSprite(watermelon_img) for i in range(2)] #2 watermelons

bomb_img = load_image('images/bomb.png',(50,60))
bombs = [FallingSprite(bomb_img) for b in range(2)]

superpower_img = load_image('images/superpower.png',(55,50))
superpowers = [FallingSprite(superpower_img) for s in range(1)] #1 superpower

crocodile_img = load_image('images/crocodile.png',(70,70))
crocodiles = [FallingSprite(crocodile_img) for c in range(2)] #2 crocodiles

capybara_image = load_image('images/capybara.png',(100,95))
capybara = Capybara(capybara_image)

# load background at the start of the game and store them to use later
def load_bg(file_name):
    img = pygame.image.load(file_name).convert()
    return pygame.transform.scale(img, (800, 600))

bg_images = {
    1: load_bg('images/level1_bg.png'),
    2: load_bg('images/level2_bg.png'),
    3: load_bg('images/level3_bg.png'),}

# fonts
title_font = pygame.font.Font(pixel_font, 36)
subtitle_font = pygame.font.Font(pixel_font, 25)
level_font = pygame.font.Font(pixel_font, 20)
score_font = pygame.font.Font(pixel_font, 30)
heart_font = pygame.font.Font(pixel_font, 30)
win_font = pygame.font.Font(pixel_font, 50)
game_over_font = pygame.font.Font(pixel_font, 50)

# instruction text to show before game start
title_text = title_font.render("CAPYBARA CATCHING WATERMELON", True, (255, 210, 63))
game_rule = subtitle_font.render('''
HOW TO PLAY 
    You have 5 Lives 
    CATCH 1 WATERMELON -> GET 1 POINT 
    TOUCH A BOMB -> LOSE 1 LIFE
    SCORE 10 POINTS -> GO TO LEVEL 2
    SCORE 20 POINTS -> GO TO LEVEL 3
IN LEVEL 3:
    TOUCH A SUPERPOWER -> GAIN 1 LIFE
    TOUCH A CROCODILE -> LOSE 2 LIVES
PRESS SPACE OR TAP TO START LEVEL 1 ''', True, (255, 255, 255))

win_text = win_font.render("YOU WIN!", True, (255, 255, 255))
game_over_text = game_over_font.render("GAME OVER!", True, (255, 0, 0))
restart_text = subtitle_font.render("Press R or TAP to play again", True, (255, 255, 255))
restart_rect = restart_text.get_rect(center=(380, 320))

# score and heart icons
score_img = pygame.image.load('images/score.png').convert_alpha()
score_icon = pygame.transform.scale(score_img, (50, 50))
heart_img = pygame.image.load('images/heart.png').convert_alpha()
heart_icon = pygame.transform.scale(heart_img, (40, 40))

# for background music , use mixer.music and do loop -1 -> so it plays forever until game finished
mixer.music.load('sound/capy_bgmusic.ogg')
# use mixer.sound for sound effects
eat_sound = mixer.Sound('sound/eating.ogg')
level2_sound = mixer.Sound('sound/Level2_bg.ogg')
level3_sound = mixer.Sound('sound/Level3_bg.ogg')
game_over = mixer.Sound('sound/game_over.ogg')
win_sound = mixer.Sound('sound/win.ogg')




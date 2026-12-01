from game_asset import *

panel = pygame.Surface((650, 350), pygame.SRCALPHA)
panel.fill((0, 0, 0, 170))

def show_intro():
    screen.blit(panel, (75, 115))
    screen.blit(title_text, (180, 70))
    screen.blit(game_rule, (200, 110))

def show_win():
    screen.blit(bg_images[3], (0, 0))
    screen.blit(win_text, (300, 250))
    screen.blit(restart_text, restart_rect)


def show_game_over():
    screen.blit(bg_images[3], (0, 0))
    screen.blit(game_over_text, (300, 250))
    screen.blit(restart_text, restart_rect)


def show_score(scores):
    screen.blit(score_font.render(str(scores), True, (255, 0, 0)), (90, 20))
    screen.blit(score_icon, (20, 10))


def show_heart(life):
    screen.blit(heart_font.render(str(life), True, (255, 0, 0)), (90, 65))
    screen.blit(heart_icon, (25, 60))


def show_level(level):
    level_text = level_font.render("Level: " + str(level), True, (0, 255, 0))
    screen.blit(level_text, (680, 10))
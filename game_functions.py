from game_asset import *

def play_background_music():
    mixer.music.stop()
    mixer.music.play(-1)

def increase_level(new_level, gravity, sound):
    bombs.append(FallingSprite(bomb_img, gravity))
    for obj in bombs + watermelons:
        obj.gravity = gravity
    sound.play()
    return new_level

# Draw the falling objects, Acceleration,  and Collision Detection
def object_falling_collides(objects,other_obj):
    collided = False
    for obj in objects:
        obj.draw(screen)
        obj.update()
        if obj.rect.colliderect(other_obj.rect):
            obj.reset()
            collided = True
    return collided

#Reset all variable to the level 1 value
def reset_game():

    scores = 0
    life = 5
    level = 1
    mixer.stop()
    win_sound_played = False
    game_over_sound_played = False
    capybara.reset()
    bombs[:] = bombs[:2]
    for obj in watermelons + bombs:
        obj.gravity = 0.05
    for obj in watermelons+bombs+superpowers+crocodiles:
        obj.reset()
    play_background_music()
    game_state = "playing"

    return game_state, scores, life, level, win_sound_played, game_over_sound_played
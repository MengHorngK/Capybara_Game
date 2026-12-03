import pygame
import asyncio
from game_screen import *
from game_functions import *

async def main():

    game_state = "intro"
    scores = 0
    life = 5
    level = 1

    win_sound_played = False
    game_over_sound_played = False

    clock = pygame.time.Clock()
    running = True
    play_background_music()

    #main game loop
    while running:
        clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            #for keyboard
            if event.type == pygame.KEYDOWN:
                if game_state == "intro":
                    if event.key == pygame.K_SPACE:
                        game_state = "playing"
                elif game_state in ("win", "game_over"):
                    if event.key in [pygame.K_r]:
                        (game_state, scores, life, level, win_sound_played, game_over_sound_played) = reset_game()

            #for touch screen using tap
            elif event.type in (pygame.FINGERDOWN, pygame.MOUSEBUTTONDOWN):
                if game_state == "intro":
                    game_state = "playing"
                elif game_state in ("win", "game_over"):
                    (game_state, scores, life, level,win_sound_played,game_over_sound_played) = reset_game()

        # intro screen
        if game_state == "intro":
            screen.blit(bg_images[1], (0, 0))
            show_intro()

        # playing screen
        elif game_state == "playing":
            screen.blit(bg_images[level], (0, 0))
            show_score(scores)
            show_heart(life)
            show_level(level)
            capybara.draw(screen)
            capybara.move()

            if object_falling_collides(watermelons,capybara):
                    scores += 1
                    eat_sound.play()
                    if scores >= 10 and level < 2:
                        level = increase_level(2,0.07,level2_sound)
                    if scores >= 20 and level < 3:
                        level = increase_level(3,0.08,level3_sound)
                    if scores >= 30:
                        game_state = "win"

            if object_falling_collides(bombs,capybara):
                life -= 1
                if life <= 0:
                    game_state = "game_over"

            # Level 3: add superpower and crocodile
            if level == 3:
                if object_falling_collides(superpowers,capybara):
                    life += 1

                if object_falling_collides(crocodiles,capybara):
                        life -= 2
                        if life <= 0:
                            game_state = "game_over"

        # winning
        elif game_state == "win":
            show_win()
            if not win_sound_played:
                mixer.music.stop()
                win_sound.play()
                win_sound_played = True
        # game over
        elif game_state == "game_over":
            show_game_over()
            if not game_over_sound_played:
                mixer.music.stop()
                game_over.play()
                game_over_sound_played = True

        pygame.display.update()
        await asyncio.sleep(0)

    pygame.quit()

asyncio.run(main())
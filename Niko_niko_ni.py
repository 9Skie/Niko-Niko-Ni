# 1 - Import Libs and defines

import pygame
import os
from random import randint

def display_score(time_since_start):
    mili_time = pygame.time.get_ticks() - time_since_start
    sec_time = int(mili_time/1000) - 1
    if sec_time < 0:
        sec_time = 0
    score_surface = font.render("Score: " + str(sec_time), False, "White")
    score_rect = score_surface.get_rect(center = (800/2, 50))
    pygame.draw.rect(screen, "Black", score_rect)
    screen.blit(score_surface, score_rect)
    return sec_time

def start_animation():
    global start_gif, start_index
    frame_surface = start_gif[int(start_index)]
    frame_rect = frame_surface.get_rect(center = (800/2, 200))
    screen.blit(frame_surface, frame_rect)
    start_index += 0.5
    if start_index >= len(start_gif):
        start_index = 0

def player_animation():
    global player_gif, player_index, player_surface, player_rect
    player_surface = player_gif[int(player_index)]
    screen.blit(player_surface, player_rect)
    player_index += 0.1
    if player_index >= len(player_gif):
        player_index = 0

def bug_animation():
    global bug_gif, bug_index, bug_surface, bug_rect_list
    bug_surface = bug_gif[int(bug_index)]
    for rect in bug_rect_list:
            screen.blit(bug_surface, rect)
    bug_index += 0.1
    if bug_index >= len(bug_gif):
        bug_index = 0

def bug_movement(bug_list):
    if len(bug_list) > 0:
        for rect in bug_list:
            rect.x -= 5
        if rect.x < -100:
            bug_list.remove(rect)
        return bug_list
    elif game_state[0] or game_state[2] == True:
        return []
    else:
        return []

def collision_check():
    global game_state, player_rect, bug_rect_list
    for rect in bug_rect_list:
        if rect.colliderect(player_rect):
            game_state[1] = False
            game_state[2] = True



# 2 - Game Initialization

pygame.init()
pygame.mixer.init(44100, -16, 1, 4096)
app_not_closed = True
game_state = [True, False, False]
# [start_screen, play_screen, lose_screen]

# This "dirname" Function Allows me to get this python file's abosulte path on my computer, then join it's path with the relative path to the resources so I can access them
this_file_absolute_path = os.path.dirname(__file__)
screen = pygame.display.set_mode((800, 400))
clock = pygame.time.Clock()
font = pygame.font.Font(os.path.join(this_file_absolute_path, "font/Pixeltype.ttf"), 50)
bg_music_start = pygame.mixer.Sound(os.path.join(this_file_absolute_path,"audio/OnLittleCatFeet.mp3"))
bg_music_play = pygame.mixer.Sound(os.path.join(this_file_absolute_path,"audio/EleventhHour.mp3"))
bg_music_lose = pygame.mixer.Sound(os.path.join(this_file_absolute_path,"audio/InMemory.mp3"))
pygame.display.set_caption("Niko Niko Ni")
pygame.time.set_timer(pygame.USEREVENT + 1, 1500)      # the spawing of sqaures



# 3 - Load Resources

# Start
start_index = 0
start_gif = []
while start_index < 100:
    gif_frame = pygame.image.load(os.path.join(this_file_absolute_path, "graphics/start/gif_frames/sprite_0" + str(start_index) + ".png")).convert()
    start_gif.append(gif_frame)
    start_index += 1
start_index = 0

start_surface = font.render("Start", False, "White")
start_rect = start_surface.get_rect(center = (800/2, 50))


# Play
sky_surface = pygame.image.load(os.path.join(this_file_absolute_path, "graphics/background/sky.png")).convert()
sky_rect1 = sky_surface.get_rect(midtop = (800/2, 0))
sky_rect2 = sky_surface.get_rect(midtop = (800/2 + 800, 0))

ground_surface = pygame.image.load(os.path.join(this_file_absolute_path, "graphics/background/ground.png")).convert()
ground_rect1 = ground_surface.get_rect(midtop = (800/2, 260))
ground_rect2 = ground_surface.get_rect(midtop = (800/2 + 800, 260))

bug_surface1 = pygame.image.load(os.path.join(this_file_absolute_path, "graphics/bug/bug1.png")).convert_alpha()
bug_surface1 = pygame.transform.rotozoom(bug_surface1, 0, 0.325)
bug_surface2 = pygame.image.load(os.path.join(this_file_absolute_path, "graphics/bug/bug2.png")).convert_alpha()
bug_surface2 = pygame.transform.rotozoom(bug_surface2, 0, 0.325)
bug_surface3 = pygame.image.load(os.path.join(this_file_absolute_path, "graphics/bug/bug3.png")).convert_alpha()
bug_surface3 = pygame.transform.rotozoom(bug_surface3, 0, 0.325)
bug_gif = [bug_surface1, bug_surface2, bug_surface3]

bug_index = 0
bug_surface = bug_gif[bug_index]
bug_rect_list = []

player_surface1 = pygame.image.load(os.path.join(this_file_absolute_path, "graphics/Niko/player_walk.png")).convert_alpha()
player_surface1 = pygame.transform.rotozoom(player_surface1, 0, 0.325)
player_surface2 = pygame.image.load(os.path.join(this_file_absolute_path, "graphics/Niko/player_stand.png")).convert_alpha()
player_surface2 = pygame.transform.rotozoom(player_surface2, 0, 0.325)
player_gif = [player_surface1, player_surface2]

player_index = 0
player_surface = player_gif[player_index]
player_rect = player_surface.get_rect(midbottom = (80, 300))
player_gravity = 0
player_jump = -20


# Lose
lose_surface = pygame.image.load(os.path.join(this_file_absolute_path, "graphics/lose.png")).convert()
retry_surface = font.render("Retry", False, "White")
retry_rect = retry_surface.get_rect(center = (800/2, 50))



# 4 - The Game

while app_not_closed:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
        
            # start_screen
            if game_state[0] == True:
                if start_rect.collidepoint(event.pos):
                    mili_time_since_start = pygame.time.get_ticks()
                    game_state[0] = False
                    game_state[1] = True
                    
            # play_screen
            if game_state[1] == True:
                if player_rect.collidepoint(event.pos):
                    if player_rect.bottom >= 275:
                        player_gravity = player_jump

            # lose_screen
            if game_state[2] == True:
                if retry_rect.collidepoint(event.pos):
                    game_state[2] = False
                    game_state[0] = True

        if event.type == pygame.KEYDOWN:

            # start_screen
            if game_state[0] == True:
                if event.key == pygame.K_RETURN:
                    mili_time_since_start = pygame.time.get_ticks()
                    game_state[0] = False
                    game_state[1] = True


            # play_screen
            if game_state[1] == True:
                if event.key == pygame.K_SPACE:
                    if player_rect.bottom == 300:
                        player_gravity = player_jump


            # lose_screen
            if game_state[2] == True:
                if event.key == pygame.K_RETURN:
                    game_state[2] = False
                    game_state[0] = True

        if event.type == pygame.USEREVENT + 1:
            if game_state[1] == True:
                mili_time = pygame.time.get_ticks() - mili_time_since_start
                sec_time = int(mili_time/1000)
                if sec_time < 1:
                    pass
                else:
                    if randint (0, 1) == 0:
                        bug_rect_list.append(bug_surface.get_rect(midbottom = (10 * randint(85, 100), 300)))
                    else:
                        bug_rect_list.append(bug_surface.get_rect(midbottom = (10 * randint(85, 100), 200)))


    if game_state[0] == True:

        bg_music_lose.stop()
        bg_music_start.set_volume(0.1)
        bg_music_start.play()

        screen.fill("Black")
        start_animation()
        screen.blit(start_surface, start_rect)


    if game_state[1] == True:
        

        bg_music_start.stop()
        bg_music_play.set_volume(0.1)
        bg_music_play.play()

        sky_rect1.x -= 1
        if sky_rect1.right <= 0:
            sky_rect1.left = 800
        screen.blit(sky_surface, sky_rect1)
        sky_rect2.x -= 1
        if sky_rect2.right <= 0:
            sky_rect2.left = 800
        screen.blit(sky_surface, sky_rect2)

        ground_rect1.x -= 5
        if ground_rect1.right <= 0:
            ground_rect1.left = 800
        screen.blit(ground_surface, ground_rect1)
        ground_rect2.x -= 5
        if ground_rect2.right <= 0:
            ground_rect2.left = 800
        screen.blit(ground_surface, ground_rect2)
        
        final_score = display_score(mili_time_since_start)

        bug_rect_list = bug_movement(bug_rect_list)
        bug_animation()

        player_gravity += 1
        player_rect.y += player_gravity
        if player_rect.bottom >= 300:
            player_rect.bottom = 300
            player_gravity = 0
        player_animation()

        collision_check()


    if game_state[2] == True:
        
        bg_music_play.stop()
        bg_music_lose.set_volume(0.1)
        bg_music_lose.play()

        # initialization
        player_rect.bottom = 300
        player_gravity = 0
        for rect in bug_rect_list:
            rect.x -= 1000
        bug_rect_list = bug_movement(bug_rect_list)
        
        screen.blit(lose_surface, (0, 0))
        screen.blit(retry_surface, retry_rect)

        score_surface = font.render("Your Score is: " + str(final_score), False, "White")
        score_rect = score_surface.get_rect(center = (800/2, 200))
        screen.blit(score_surface, score_rect)


    pygame.display.update()
    clock.tick(60)
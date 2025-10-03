import os
import pygame
from pygame import mixer
import os
import random
import csv
import pygame.font
import button
import answers
import questions
import pygame.draw
import pygame.time
from pygame.locals import *
from email.mime.text import MIMEText

import sys
import smtplib

mixer.init()
pygame.init()

# get email from arguments
try:
  email = str(sys.argv[1])
  # print(email)
except Exception:
  email = None
  print("Email not entered")

# get the display info object
info = pygame.display.Info()

# Define the base resolution
BASE_WIDTH = 1280
BASE_HEIGHT = 720

# Get the display info object
info = pygame.display.Info()

# Calculate the maximum allowed window size based on the display resolution
MAX_WIDTH = min(1600, info.current_w)
MAX_HEIGHT = min(900, info.current_h)

# Calculate the scale factor
SCALE_FACTOR_X = MAX_WIDTH / BASE_WIDTH
SCALE_FACTOR_Y = MAX_HEIGHT / BASE_HEIGHT
SCALE_FACTOR = min(SCALE_FACTOR_X, SCALE_FACTOR_Y)

# Set the window size
SCREEN_WIDTH = int(BASE_WIDTH * SCALE_FACTOR)
SCREEN_HEIGHT = int(BASE_HEIGHT * SCALE_FACTOR)

# Create the window with the calculated size
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.HWSURFACE | pygame.DOUBLEBUF)
pygame.display.set_caption('Shooter')

pygame_icon = pygame.image.load('game-controller.png')
pygame.display.set_icon(pygame_icon)

#set framerate
clock = pygame.time.Clock()
FPS = 60
health_bar_width = int(SCREEN_WIDTH * 0.3)



#define game variables
GRAVITY = 0.75
SCROLL_THRESH = 400
ROWS = 16
COLS = 150
TILE_SIZE = SCREEN_HEIGHT // ROWS
TILE_TYPES = 21
MAX_LEVELS = 9
screen_scroll = 0
bg_scroll = 0
level = 1
start_game = False
start_intro = False


#define player action variables
moving_left = False
moving_right = False
shoot = False
coin = False


#load music and sounds
menuMusic = pygame.mixer.Sound('audio/music2.mp3')
gameMusic = pygame.mixer.Sound('audio/music1.mp3')

menuMusic.play(-1, 0, 1000)
menuMusic.set_volume(0.2)

jump_fx = pygame.mixer.Sound('audio/jump.wav')
jump_fx.set_volume(0.05)
shot_fx = pygame.mixer.Sound('audio/shot.wav')
shot_fx.set_volume(0.2)


#load images
#button images
start_img = pygame.image.load('img/start_btn.png').convert_alpha()
start_img = pygame.transform.scale(pygame.image.load('img/start_btn.png').convert_alpha(), (start_img.get_width() // 2, start_img.get_height() // 2))
exit_img = pygame.image.load('img/quit_btn.png').convert_alpha()
exit_img = pygame.transform.scale(pygame.image.load('img/quit_btn.png').convert_alpha(), (exit_img.get_width() // 2, exit_img.get_height() // 2))
controls_img = pygame.image.load('img/controls_btn.png').convert_alpha()
controls_img = pygame.transform.scale(pygame.image.load('img/controls_btn.png').convert_alpha(), (controls_img.get_width() // 2, controls_img.get_height() // 2))
restart_img = pygame.image.load('img/restart_btn.png').convert_alpha()
restart_img = pygame.transform.scale(pygame.image.load('img/restart_btn.png').convert_alpha(), (restart_img.get_width() // 2, restart_img.get_height() // 2))
back_to_main_menu_img = pygame.image.load('img/exit_btn.png').convert_alpha()
back_to_main_menu_img = pygame.transform.scale(pygame.image.load('img/exit_btn.png').convert_alpha(), (back_to_main_menu_img.get_width() // 2, back_to_main_menu_img.get_height() // 2))
home_img = pygame.image.load('img/home_btn.png').convert_alpha()
home_img = pygame.transform.scale(pygame.image.load('img/home_btn.png').convert_alpha(), (home_img.get_width() // 2, home_img.get_height() // 2))
play_img = pygame.image.load('img/play_btn.png').convert_alpha()
play_img = pygame.transform.scale(pygame.image.load('img/play_btn.png').convert_alpha(), (play_img.get_width() // 2, play_img.get_height() // 2))






#background
pine1_img = pygame.image.load(os.path.join('img/background/pine1.png')).convert_alpha()
print (os.path.join('img/background/pine1.png'))
pine1_img = pygame.transform.scale(pine1_img, (SCREEN_WIDTH, SCREEN_HEIGHT//2))

pine2_img = pygame.image.load('img/background/pine2.png').convert_alpha()
pine2_img = pygame.transform.scale(pine2_img, (SCREEN_WIDTH, SCREEN_HEIGHT//2))

mountain_img = pygame.image.load('img/background/mountain.png').convert_alpha()
mountain_img = pygame.transform.scale(mountain_img, (SCREEN_WIDTH, SCREEN_HEIGHT))

sky_img = pygame.image.load('img/background/sky_cloud.png').convert_alpha()
sky_img = pygame.transform.scale(sky_img, (SCREEN_WIDTH, SCREEN_HEIGHT))
#store tiles in a list
img_list = []
for x in range(TILE_TYPES):
  img = pygame.image.load(f'img/tile/{x}.png')
  img = pygame.transform.scale(img, (TILE_SIZE, TILE_SIZE))
  img_list.append(img)
#bullet
bullet_img = pygame.image.load('img/icons/bullet.png').convert_alpha()

#pick up boxes
health_box_img = pygame.image.load('img/icons/health_box.png').convert_alpha()
ammo_box_img = pygame.image.load('img/icons/ammo_box.png').convert_alpha()
coin_box_img = pygame.image.load('img/icons/coin_box.png').convert_alpha()
item_boxes = {
  'Health'	: health_box_img,
  'Ammo'		: ammo_box_img,
  'Coin'	: coin_box_img,
}
BG = pygame.image.load("wallpaper1.png")
BG = pygame.transform.scale(BG, (SCREEN_WIDTH, SCREEN_HEIGHT))

GBG = pygame.image.load("quizwallpaper.png")
GBG = pygame.transform.scale(GBG, (SCREEN_WIDTH, SCREEN_HEIGHT))


loading = pygame.image.load("loading.png")
loading = pygame.transform.scale(loading, (SCREEN_WIDTH, SCREEN_HEIGHT))

#define colours

RED = (255, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
BLACK = (0, 0, 0)
PINK = (235, 65, 54)

#define font
font = pygame.font.SysFont(None, 25)
large_font = pygame.font.Font(None, 60)
medium_font = pygame.font.Font(None, 40)


easyQuestions = questions.easy 
easyAnswers =  answers.easy
mediumQuestions = questions.medium 
mediumAnswers =  answers.medium
hardQuestions = questions.hard
hardAnswers =  answers.hard
question_keys = list(easyQuestions.keys()) 

easy_questions_list = list(easyQuestions.values())
medium_questions_list = list(mediumQuestions.values())
hard_questions_list = list(hardQuestions.values())

easy_answers_list = list(easyAnswers.values())
medium_answers_list = list(mediumAnswers.values())
hard_answers_list = list(hardAnswers.values())

# print(easy_questions_list)

answered_correct = []
answered_wrong = []

# Shuffle the questions randomly
random.shuffle(question_keys) 

# Zip the questions into a list of tuples
question_tuples = list(zip(range(1, len(question_keys) + 1), question_keys)) 

# Define the text box properties
text_box_color = (0, 0, 0)
text_box_x = SCREEN_WIDTH//2.8
text_box_y = SCREEN_HEIGHT//1.5
text_box_width = 600 // SCALE_FACTOR
text_box_height = 60 // SCALE_FACTOR

                 
def render_text(text, font,color, x, y):
    font = pygame.font.Font(None, 65)
    text_surface = font.render(text, True, color)
    screen.blit(text_surface, (x, y))
    font_surface = font.render(text, True, color)
    


# Define a function to handle the text box events
def handle_text_box(event, text, color=text_box_color, x=text_box_x, y=text_box_y, width=text_box_width, height=text_box_height):
    # Clear the text box rectangle
    pygame.draw.rect(screen, (255, 255, 255), (x, y, width, height))
    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_RETURN:
            return text
        elif event.key == pygame.K_BACKSPACE:
            text = text[:-1]
        else:
            text += event.unicode

        

        # Render the user input as a text surface
        render_text(text,font, color, x, y)
        pygame.display.flip()

    return text

def check_answer(user_input, correct_answer):
    if user_input.strip().lower() == correct_answer.strip().lower():
        return True
    else:
        print(f"User input: {user_input}")
        print(f"Correct answer: {correct_answer}")
        return False






def draw_text(text, font, text_col, x, y):
  img = font.render(text, True, text_col)
  screen.blit(img, (x, y))

def get_font(size): 
    return pygame.font.Font("Roboto-Black.ttf", size)

def draw_bg():
  screen.blit(BG ,(0,0))
  width = sky_img.get_width()
  for x in range(7):
    screen.blit(sky_img, ((x * width) - bg_scroll * 0.5, 0))
    screen.blit(mountain_img, ((x * width) - bg_scroll * 0.6, SCREEN_HEIGHT - mountain_img.get_height() - 300))
    screen.blit(pine1_img, ((x * width) - bg_scroll * 0.7, SCREEN_HEIGHT - pine1_img.get_height() - 150))
    screen.blit(pine2_img, ((x * width) - bg_scroll * 0.8, SCREEN_HEIGHT - pine2_img.get_height()))


#display  controls screen
def display_controls():
    screen.blit(GBG, (0,0))
    draw_text("CONTROLS", fontgame, "Blue", text_x, text_y+20)
    draw_text("A - D: Move", medium_font, WHITE, text_x, text_y + 150)
    draw_text("W: Jump", medium_font, WHITE, text_x, text_y + 200)
    draw_text("Spacebar: Shoot", medium_font, WHITE, text_x, text_y + 250)
    draw_text("Esc: Pause", medium_font, WHITE, text_x, text_y + 300)
    draw_text("Enter: Submit answer", medium_font, WHITE, text_x, text_y + 350)
    draw_text("Backspace: Delete answer", medium_font, WHITE, text_x, text_y + 400)
    pygame.display.flip()




#function to reset level
def reset_level():
  enemy_group.empty()
  bullet_group.empty()
  coins_group.empty()
  item_box_group.empty()
  decoration_group.empty()
  water_group.empty()
  exit_group.empty()
  

  #create empty tile list
  data = []
  for row in range(ROWS):
    r = [-1] * COLS
    data.append(r)

  return data



class Character(pygame.sprite.Sprite):
  def __init__(self, char_type, x, y, scale, speed, ammo, coin):
    pygame.sprite.Sprite.__init__(self)
    self.alive = True
    self.char_type = char_type
    self.speed = speed 
    self.ammo = ammo
    self.start_ammo = ammo
    self.shoot_cooldown = 0
    self.coins = coin
    self.health = 100
    self.max_health = self.health
    self.direction = 1
    self.vel_y = 0
    self.jump = False
    self.in_air = True
    self.flip = False
    self.animation_list = []
    self.frame_index = 0
    self.action = 0
    self.update_time = pygame.time.get_ticks()
    #ai specific variables
    self.move_counter = 0
    self.vision = pygame.Rect(0, 0, 150, 20)
    self.idling = False
    self.idling_counter = 0
    
    #load all images for the players
    animation_types = ['Idle', 'Run', 'Jump', 'Death']
    for animation in animation_types:
      #reset temporary list of images
      temp_list = []
      #count number of files in the folder
      num_of_frames = len(os.listdir(f'img/{self.char_type}/{animation}'))
      for i in range(num_of_frames - 1):
        img = pygame.image.load(f'img/{self.char_type}/{animation}/{i}.png').convert_alpha()
        img = pygame.transform.scale(img, (int(img.get_width() * scale), int(img.get_height() * scale)))
        temp_list.append(img)
      self.animation_list.append(temp_list)

    self.image = self.animation_list[self.action][self.frame_index]
    self.rect = self.image.get_rect()
    self.rect.center = (x, y)
    self.width = self.image.get_width()
    self.height = self.image.get_height()


  def update(self):
    self.update_animation()
    self.check_alive()
    #update cooldown
    if self.shoot_cooldown > 0:
      self.shoot_cooldown -= 1



  def move(self, moving_left, moving_right):
    # reset movement variables
    screen_scroll = 0
    dx = 0
    dy = 0
    

    # assign movement variables if moving left or right
    if moving_left:
        dx = -self.speed // SCALE_FACTOR
        #print(dx)
        self.flip = True
        self.direction = -1
    if moving_right:
        dx = self.speed // SCALE_FACTOR + 1.0
        self.flip = False
        self.direction = 1
        #print(dx)






    

    

    for enemy in enemy_group:
      if self.char_type == 'player' and enemy.char_type == 'enemy':
        if enemy.alive:
          if pygame.sprite.collide_rect(self, enemy):
            if self.direction == 1:
              self.rect.right = enemy.rect.left
            else:
              self.rect.left = enemy.rect.right

            #if the player is trying to jump over the enemy
            if self.jump and self.vel_y < 0:
              #adjust the player's position so they are above the enemy
              self.rect.y -= enemy.height
              #disable collision detection between the player and the enemy while the jump is in progress
              # self.rect.colliderect = lambda rect: False

    #jump
    if self.jump == True and self.in_air == False:
      self.vel_y = -14
      self.jump = False
      self.in_air = True

    #apply gravity
    self.vel_y += GRAVITY
    if self.vel_y > 10:
      self.vel_y
    dy += self.vel_y

    #check for collision
    for tile in world.obstacle_list:
      #check collision in the x direction
      if tile[1].colliderect(self.rect.x + dx, self.rect.y, self.width, self.height):
        dx = 0
        #if the ai has hit a wall then make it turn around
        if self.char_type == 'enemy':
          self.direction *= -1
          self.move_counter = 0
      #check for collision in the y direction
      if tile[1].colliderect(self.rect.x, self.rect.y + dy, self.width, self.height):
        #check if below the ground, i.e. jumping
        if self.vel_y < 0:
          self.vel_y = 0
          dy = tile[1].bottom - self.rect.top
        #check if above the ground, i.e. falling
        elif self.vel_y >= 0:
          self.vel_y = 0
          self.in_air = False
          dy = tile[1].top - self.rect.bottom

    #check for collision with water
    if pygame.sprite.spritecollide(self, water_group, False):
      self.health = 0

    #check for collision with exit
    level_complete = False
    if pygame.sprite.spritecollide(self, exit_group, False):
      level_complete = True

    #check if fallen off the map
    if self.rect.bottom > SCREEN_HEIGHT:
      self.health = 0


    #check if going off the edges of the screen
    if self.char_type == 'player':
      if self.rect.left + dx < 0 or self.rect.right + dx > SCREEN_WIDTH:
        dx = 0

    #update rectangle position
    self.rect.x += dx
    self.rect.y += dy

    #update scroll based on player position

    if self.char_type=="player":
          if (self.rect.right > SCREEN_WIDTH - SCROLL_THRESH and bg_scroll < (world.level_length * TILE_SIZE) - SCREEN_WIDTH) or (self.rect.left < SCROLL_THRESH and bg_scroll > abs(dx)):
           self.rect.x -= dx
           screen_scroll = -dx

    return screen_scroll, level_complete

          



  def shoot(self):
    if self.shoot_cooldown == 0 and self.ammo > 0:
      self.shoot_cooldown = 20
      bullet = Bullet(self.rect.centerx + (0.75 * self.rect.size[0] * self.direction), self.rect.centery, self.direction)
      bullet_group.add(bullet)
      #reduce ammo
      self.ammo -= 1
      shot_fx.play()


  def ai(self):
      if self.alive and player.alive:
        if self.idling == False and random.randint(1, 200) == 1:
          self.update_action(0)#0: idle
          self.idling = True
          self.idling_counter = 50
        #check if the ai in near the player
        if self.vision.colliderect(player.rect):
          #stop running and face the player
          self.update_action(0)#0: idle
          #shoot
          self.shoot()
        else:
          if self.idling == False:
            if self.direction == 1:
              ai_moving_right = True
            else:
              ai_moving_right = False
            ai_moving_left = not ai_moving_right
            self.move(ai_moving_left, ai_moving_right)
            self.update_action(1)#1: run
            self.move_counter += 1
            #update ai vision as the enemy moves
            self.vision.center = (self.rect.centerx + 75 * self.direction, self.rect.centery)

            if self.move_counter > TILE_SIZE:
              self.direction *= -1
              self.move_counter *= -1
          else:
            self.idling_counter -= 1
            if self.idling_counter <= 0:
              self.idling = False

      #scroll
      self.rect.x += screen_scroll



  def update_animation(self):
    #update animation
    ANIMATION_COOLDOWN = 100
    #update image depending on current frame
    self.image = self.animation_list[self.action][self.frame_index]
    #check if enough time has passed since the last update
    if pygame.time.get_ticks() - self.update_time > ANIMATION_COOLDOWN:
      self.update_time = pygame.time.get_ticks()
      self.frame_index += 1
    #if the animation has run out the reset back to the start
    if self.frame_index >= len(self.animation_list[self.action]):
      if self.action == 3:
        self.frame_index = len(self.animation_list[self.action]) - 1
      else:
        self.frame_index = 0



  def update_action(self, new_action):
    #check if the new action is different to the previous one
    if new_action != self.action:
      self.action = new_action
      #update the animation settings
      self.frame_index = 0
      self.update_time = pygame.time.get_ticks()



  def check_alive(self):
    if self.health <= 0:
      self.health = 0
      self.speed = 0
      self.alive = False
      self.update_action(3)


  def draw(self):
    screen.blit(pygame.transform.flip(self.image, self.flip, False), self.rect)

def reset_game():
    global level, screen_scroll, bg_scroll, player, world, health_bar
    level = 1
    screen_scroll = 0
    bg_scroll = 0
    player = None
    world = None
    health_bar = None

class World():
  def __init__(self):
    self.obstacle_list = []

  def process_data(self, data):
    self.level_length = len(data[0])
    #iterate through each value in level data file
    for y, row in enumerate(data):
      for x, tile in enumerate(row):
        if tile >= 0:
          img = img_list[tile]
          img_rect = img.get_rect()
          img_rect.x = x * TILE_SIZE
          img_rect.y = y * TILE_SIZE
          tile_data = (img, img_rect)
          if tile >= 0 and tile <= 8:
            self.obstacle_list.append(tile_data)
          elif tile >= 9 and tile <= 10:
            water = Water(img, x * TILE_SIZE, y * TILE_SIZE)
            water_group.add(water)
          elif tile >= 11 and tile <= 14:
            decoration = Decoration(img, x * TILE_SIZE, y * TILE_SIZE)
            decoration_group.add(decoration)
          elif tile == 15:#create player
            player = Character('player', x * TILE_SIZE, y * TILE_SIZE, 1.5 * SCALE_FACTOR, 11 , 20, 0)
            health_bar = HealthBar(10, 10, player.health, player.health)
          elif tile == 16:#create enemies
            enemy = Character('enemy', x * TILE_SIZE, y * TILE_SIZE,  1.5 * SCALE_FACTOR, 2, 20, 0)
            enemy_group.add(enemy)
          elif tile == 17:#create ammo box
            item_box = ItemBox('Ammo', x * TILE_SIZE, y * TILE_SIZE)
            item_box_group.add(item_box)
          elif tile == 18:#create coin box
            item_box = ItemBox('Coin', x * TILE_SIZE, y * TILE_SIZE)
            item_box_group.add(item_box)
          elif tile == 19:#create health box
            item_box = ItemBox('Health', x * TILE_SIZE, y * TILE_SIZE)
            item_box_group.add(item_box)
          elif tile == 20:#create exit
            exit = Exit(img, x * TILE_SIZE, y * TILE_SIZE)
            exit_group.add(exit)

    return player, health_bar


  def draw(self):
    for tile in self.obstacle_list:
      tile[1][0] += screen_scroll
      screen.blit(tile[0], tile[1])


class Decoration(pygame.sprite.Sprite):
  def __init__(self, img, x, y):
    pygame.sprite.Sprite.__init__(self)
    self.image = img
    self.rect = self.image.get_rect()
    self.rect.midtop = (x + TILE_SIZE // 2, y + (TILE_SIZE - self.image.get_height()))

  def update(self):
    self.rect.x += screen_scroll

class Button():
  def __init__(self,x, y, image, scale,):
    width = image.get_width()
    height = image.get_height()
    self.image = pygame.transform.scale(image, (int(width * scale), int(height * scale)))
    self.rect = self.image.get_rect()
    self.rect.topleft = (x, y)
    self.clicked = False

  def draw(self, surface):
    action = False

    #get mouse position
    pos = pygame.mouse.get_pos()

    #check mouseover and clicked conditions
    if self.rect.collidepoint(pos):
      if pygame.mouse.get_pressed()[0] == 1 and self.clicked == False:
        action = True
        self.clicked = True
      else:
          self.color = self.color
    else:
        self.color = WHITE


    if pygame.mouse.get_pressed()[0] == 0:
      self.clicked = False

    #draw button
    surface.blit(self.image, (self.rect.x, self.rect.y))

    return action
  
game_paused = False


class Water(pygame.sprite.Sprite):
  def __init__(self, img, x, y):
    pygame.sprite.Sprite.__init__(self)
    self.image = img
    self.rect = self.image.get_rect()
    self.rect.midtop = (x + TILE_SIZE // 2, y + (TILE_SIZE - self.image.get_height()))

  def update(self):
    self.rect.x += screen_scroll

class Exit(pygame.sprite.Sprite):
  def __init__(self, img, x, y):
    pygame.sprite.Sprite.__init__(self)
    self.image = img
    self.rect = self.image.get_rect()
    self.rect.midtop = (x + TILE_SIZE // 2, y + (TILE_SIZE - self.image.get_height()))

  def update(self):
    self.rect.x += screen_scroll


class ItemBox(pygame.sprite.Sprite):
  def __init__(self, item_type, x, y):
    pygame.sprite.Sprite.__init__(self)
    self.item_type = item_type
    self.image = item_boxes[self.item_type]
    self.rect = self.image.get_rect()
    self.rect.midtop = (x + TILE_SIZE // 2, y + (TILE_SIZE - self.image.get_height()))


  def update(self):
    #scroll
    self.rect.x += screen_scroll
    #check if the player has picked up the box
    if pygame.sprite.collide_rect(self, player):
      #check what kind of box it was
      if self.item_type == 'Health':
        player.health += 25
        if player.health > player.max_health:
          player.health = player.max_health
      elif self.item_type == 'Ammo':
        player.ammo += 15
      elif self.item_type == 'Coin':
        player.coins += 1
      #delete the item box
      self.kill()


class HealthBar():
  def __init__(self, x, y, health, max_health):
    self.x = x
    self.y = y
    self.health = health
    self.max_health = max_health

  def draw(self, health):
    #update with new health
    self.health = health
    #calculate health ratio
    ratio = self.health / self.max_health
    pygame.draw.rect(screen, BLACK, (self.x - 2, self.y - 2, health_bar_width +4, 34))
    pygame.draw.rect(screen, RED, (self.x, self.y, health_bar_width, 30))
    pygame.draw.rect(screen, GREEN, (self.x, self.y, health_bar_width*ratio, 30))

game_over = True
class Bullet(pygame.sprite.Sprite):
  def __init__(self, x, y, direction):
    pygame.sprite.Sprite.__init__(self)
    self.speed = 12
    self.image = bullet_img
    self.rect = self.image.get_rect()
    self.rect.center = (x, y)
    self.direction = direction

  def update(self):
    #move bullet
    self.rect.x += (self.direction * self.speed) + screen_scroll
    #check if bullet has gone off screen
    if self.rect.right < 0 or self.rect.left > SCREEN_WIDTH:
      self.kill()
    #check for collision with level
    for tile in world.obstacle_list:
      if tile[1].colliderect(self.rect):
        self.kill()

    #check collision with characters
    if pygame.sprite.spritecollide(player, bullet_group, False):
      if player.alive:
        player.health -= 5
        self.kill()
    for enemy in enemy_group:
      if pygame.sprite.spritecollide(enemy, bullet_group, False):
        if enemy.alive:
          enemy.health -= 50
          self.kill()



class Coin(pygame.sprite.Sprite):
  def __init__(self, x, y, ):
    pygame.sprite.Sprite.__init__(self)
    self.image = coin_box_img
    self.rect = self.image.get_rect()
    self.rect.center = (x, y)
    self.width = self.image.get_width()
    self.height = self.image.get_height()



  def update(self):
    #scroll
    self.rect.x += screen_scroll



class ScreenFade():
  def __init__(self, direction, colour, speed):
    self.direction = direction
    self.colour = colour
    self.speed = speed
    self.fade_counter = 0


  def fade(self):
    fade_complete = False
    self.fade_counter += self.speed
    if self.direction == 1:#whole screen fade
      pygame.draw.rect(screen, self.colour, (0 - self.fade_counter, 0, SCREEN_WIDTH // 2, SCREEN_HEIGHT))
      pygame.draw.rect(screen, self.colour, (SCREEN_WIDTH // 2 + self.fade_counter, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
      pygame.draw.rect(screen, self.colour, (0, 0 - self.fade_counter, SCREEN_WIDTH, SCREEN_HEIGHT // 2))
      pygame.draw.rect(screen, self.colour, (0, SCREEN_HEIGHT // 2 +self.fade_counter, SCREEN_WIDTH, SCREEN_HEIGHT))
    if self.direction == 2:#vertical screen fade down
      pygame.draw.rect(screen, self.colour, (0, 0, SCREEN_WIDTH, 0 + self.fade_counter))
    if self.fade_counter >= SCREEN_WIDTH:
      fade_complete = True

    return fade_complete


#create screen fades
intro_fade = ScreenFade(1, BLACK, 4)
death_fade = ScreenFade(2, PINK, 4)


#create buttons
start_button = button.Button(SCREEN_WIDTH // 2 - 130, SCREEN_HEIGHT // 2 - 100, start_img, 1, )
exit_button = button.Button(SCREEN_WIDTH // 2 - 130, SCREEN_HEIGHT // 2 + 180, exit_img, 1, )
restart_button = button.Button(SCREEN_WIDTH // 2 - 80, SCREEN_HEIGHT // 2 - 50, restart_img, 1, )
back_to_main_menu_button = button.Button(SCREEN_WIDTH // 2 + 200, SCREEN_HEIGHT // 2 + 100, back_to_main_menu_img, 0.5, )
controls_button = button.Button(SCREEN_WIDTH // 2 - 130, SCREEN_HEIGHT // 2 + 40, controls_img, 1, )
home_button = button.Button(SCREEN_WIDTH // 2 - 250, SCREEN_HEIGHT // 2 -50 , home_img, 1, )
play_button = button.Button(SCREEN_WIDTH // 2 + 100, SCREEN_HEIGHT // 2 - 50, play_img, 1, )



#create sprite groups
enemy_group = pygame.sprite.Group()
bullet_group = pygame.sprite.Group()
coins_group = pygame.sprite.Group()
item_box_group = pygame.sprite.Group()
decoration_group = pygame.sprite.Group()
water_group = pygame.sprite.Group()
exit_group = pygame.sprite.Group()




#create empty tile list
world_data = []
for row in range(ROWS):
  r = [-1] * COLS
  world_data.append(r)
#load in level data and create world
with open(f'level{level}_data.csv', newline='') as csvfile:
  reader = csv.reader(csvfile, delimiter=',')
  for x, row in enumerate(reader):
    for y, tile in enumerate(row):
      world_data[x][y] = int(tile)
world = World()
player, health_bar = world.process_data(world_data)



# Initialize font and text position

text_color = ("Red")
text_x = SCREEN_WIDTH // 2 - 300
text_y = SCREEN_HEIGHT // 2 - 300

fontgame = pygame.font.SysFont('Roboto-Black.ttf', 150)


user_input = ''
user_score = 0
num_incorrect = 0
current_question = 0


go = True

run = True
while run:

 clock.tick(FPS)

 if start_game == False:

  screen.blit(BG, (0,0))
  draw_text("MAIN MENU", fontgame, text_color, text_x, text_y)  
  #add buttons
  if start_button.draw(screen):
   
   start_game = True
   start_intro = True

   menuMusic.stop()
   gameMusic.play(-1, 0, 2000)
   gameMusic.set_volume(0.2)


  if exit_button.draw(screen):
   run = False
  if controls_button.draw(screen):
      go = True
      display_controls()
      while go:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        break
                if back_to_main_menu_button.draw(screen):
                 go = False
                  
            pygame.display.update()

 elif game_paused:
      screen.blit(GBG, (0,0))
    
      if restart_button.draw(screen):
        game_paused = False
        death_fade.fade_counter = 0
        start_intro = True
        bg_scroll = 0
        world_data = reset_level()
        #load in level data and create world
        with open(f'level{level}_data.csv', newline='') as csvfile:
         reader = csv.reader(csvfile, delimiter=',')
         for x, row in enumerate(reader):
           for y, tile in enumerate(row):
            world_data[x][y] = int(tile)
        world = World()
        player, health_bar = world.process_data(world_data)
      elif home_button.draw(screen):
        game_paused = False
        death_fade.fade_counter = 0
        start_intro = True
        bg_scroll = 0
        world_data = reset_level()
        #load in level data and create world
        with open(f'level{level}_data.csv', newline='') as csvfile:
         reader = csv.reader(csvfile, delimiter=',')
         for x, row in enumerate(reader):
           for y, tile in enumerate(row):
            world_data[x][y] = int(tile)
        world = World()
        player, health_bar = world.process_data(world_data)
        start_game = False

      elif play_button.draw(screen):
        game_paused = False






 else:
    
  #update background
  draw_bg()
  #draw world map
  world.draw()
  #show player health
  health_bar.draw(player.health)
  #show ammo
  draw_text('AMMO: ', medium_font, WHITE, SCREEN_WIDTH//1.5, 20)
  for x in range(player.ammo):
   screen.blit(bullet_img, (SCREEN_WIDTH//1.35 + (x * 10), 30))
  #show grenades
  draw_text('COIN: ', medium_font, WHITE, SCREEN_WIDTH//2, 20)
  for x in range(player.coins):
   screen.blit(coin_box_img, (SCREEN_WIDTH//1.82 + (x * 10), 20))


  player.update()
  player.draw()

  for enemy in enemy_group:
   enemy.ai()
   enemy.update()
   enemy.draw()

  #update and draw groups
  bullet_group.update()
  item_box_group.update()
  decoration_group.update()
  water_group.update()
  exit_group.update()
  bullet_group.draw(screen)
  item_box_group.draw(screen)
  decoration_group.draw(screen)
  water_group.draw(screen)
  exit_group.draw(screen)

  #show intro
  if start_intro == True:
   if intro_fade.fade():
    start_intro = False
    intro_fade.fade_counter = 0


  #update player actions
  if player.alive:
   #shoot bullets
   if shoot:
    player.shoot()
   if player.in_air:
    player.update_action(2)#2: jump
   elif moving_left or moving_right:
    player.update_action(1)#1: run
   else:
    player.update_action(0)#0: idle
   screen_scroll, level_complete = player.move(moving_left, moving_right)
   bg_scroll -= screen_scroll
   #check if player has completed the level
   current_question = random.randint(0,9)
   quiz =True
   
   while level_complete:


      if level <= 3: 
        while quiz:
            screen.blit(loading, (0,0))
            pygame.display.flip()
            pygame.time.wait(1000)
            quiz = False
            while easy_questions_list[current_question] in answered_correct:
              random.randint(0,9)
        screen.blit(GBG, (0,0))
        text = medium_font.render(f"Question {current_question + 1}: {easy_questions_list[current_question]}", True, "white")
        screen.blit(text, (SCREEN_WIDTH//4, SCREEN_HEIGHT//4))

        # Draw the text box rectangle
        pygame.draw.rect(screen, "white", (text_box_x, text_box_y, text_box_width, text_box_height))

        # Render the user input as a text surface
        render_text(user_input,font, "black", text_box_x, text_box_y)

        # Display the user's score
        score_text = medium_font.render(f"Score: {user_score}", True, "white")
        screen.blit(score_text, (SCREEN_WIDTH//2, SCREEN_HEIGHT//2.3))

        # Display the number of incorrect answers
        incorrect_text = medium_font.render(f"Incorrect: {num_incorrect}", True, "white")
        screen.blit(incorrect_text, (SCREEN_WIDTH//3, SCREEN_HEIGHT//2.3))
        start_intro = True

        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                user_input = handle_text_box(event, user_input, text_box_color, text_box_x, text_box_y, text_box_width, text_box_height)
                if event.key == pygame.K_RETURN:
                    if check_answer(user_input, easy_answers_list[current_question]):
                        # Increment the user's score
                        start_intro = True
                        level += 1
                        bg_scroll = 0
                        world_data = reset_level()
                        user_score += 1

                        # Display a message indicating that the answer is correct
                        draw_text("You can go on Gamer", font, "green", 250, 350)
                        pygame.display.flip()
                        pygame.time.wait(1000)
                        print(f"User input: {user_input}")
                        print(f"Correct answer: {easy_answers_list[current_question]}")

                        

                        if not easy_questions_list[current_question] in answered_wrong :
                          answered_correct.append(easy_questions_list[current_question])
                          print(f"Adding to list: {easy_questions_list[current_question]} {answered_correct[0]}")

                        # Move on to the next question
                        current_question = random.randint(0,9)
                        user_input = ''
                        # Display the current question
                        screen.blit(GBG, (0,0))
                        text = font.render(f"Question {current_question + 1}: {easy_questions_list.count}", True, (0, 0, 0))
                        screen.blit(text, (50, 50))
                        pygame.display.flip()
                        # Load in level data and create world
                        world_data = []
                        world_data = reset_level()
                        for row in range(ROWS):
                            r = [-1] * COLS
                            world_data.append(r)
                        with open(f'level{level}_data.csv', newline='') as csvfile:
                            reader = csv.reader(csvfile, delimiter=',')
                            for x, row in enumerate(reader):
                                for y, tile in enumerate(row):
                                    world_data[x][y] = int(tile)
                        world = World()
                        player, health_bar = world.process_data(world_data)
                        level_complete = False

                    else:
                        # Display a message indicating that the answer is incorrect
                        draw_text("Sorry, Please Ty Again", font, "red", 250, 350)
                        pygame.display.flip()
                        pygame.time.wait(1000)
                        # Increment the number of incorrect answers
                        num_incorrect += 1
                        if num_incorrect >= 3:
                            user_input = ''
                            start_intro = True
                            bg_scroll = 0
                            world_data = reset_level()
                            user_score += 1
                            world_data = []
                            world_data = reset_level()
                            for row in range(ROWS):
                                r = [-1] * COLS
                                world_data.append(r)
                            with open(f'level{level}_data.csv', newline='') as csvfile:
                                reader = csv.reader(csvfile, delimiter=',')
                                for x, row in enumerate(reader):
                                    for y, tile in enumerate(row):
                                        world_data[x][y] = int(tile)
                            world = World()
                            player, health_bar = world.process_data(world_data)

                            print(f"Adding to list: {easy_questions_list[current_question]}")
                            answered_wrong.append(easy_questions_list[current_question])

                            level_complete = False
      elif level <= 6:
        while quiz:
            screen.blit(loading, (0,0))
            pygame.display.flip()
            pygame.time.wait(1000)
            quiz = False
        screen.blit(GBG, (0,0))
        text = medium_font.render(f"Question {current_question + 1}: {medium_questions_list[current_question]}", True, "white")
        screen.blit(text, (SCREEN_WIDTH//4, SCREEN_HEIGHT//4))

        # Draw the text box rectangle
        pygame.draw.rect(screen, "white", (text_box_x, text_box_y, text_box_width, text_box_height))

        # Render the user input as a text surface
        render_text(user_input,font, "black", text_box_x, text_box_y)

        # Display the user's score
        score_text = medium_font.render(f"Score: {user_score}", True, "white")
        screen.blit(score_text, (SCREEN_WIDTH//2, SCREEN_HEIGHT//2.3))

        # Display the number of incorrect answers
        incorrect_text = medium_font.render(f"Incorrect: {num_incorrect}", True, "white")
        screen.blit(incorrect_text, (SCREEN_WIDTH//3, SCREEN_HEIGHT//2.3))
        start_intro = True

        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                user_input = handle_text_box(event, user_input, text_box_color, text_box_x, text_box_y, text_box_width, text_box_height)
                if event.key == pygame.K_RETURN:
                    if check_answer(user_input, medium_answers_list[current_question]):
                        # Increment the user's score
                        start_intro = True
                        level += 1
                        bg_scroll = 0
                        world_data = reset_level()
                        user_score += 1

                        # Display a message indicating that the answer is correct
                        draw_text("You can go on Gamer", font, "green", 250, 350)
                        pygame.display.flip()
                        pygame.time.wait(1000)
                        print(f"User input: {user_input}")
                        print(f"Correct answer: {medium_answers_list[current_question]}")

                        if not medium_questions_list[current_question] in answered_wrong :
                          answered_correct.append(medium_questions_list[current_question])
                          print(f"Adding to list: {medium_questions_list[current_question]} {answered_correct[0]}")


                        # Move on to the next question
                        current_question = random.randint(0,9)
                        user_input = ''
                        # Display the current question
                        screen.blit(GBG, (0,0))
                        text = font.render(f"Question {current_question + 1}: {medium_questions_list[current_question]}", True, (0, 0, 0))
                        screen.blit(text, (50, 50))
                        pygame.display.flip()
                        # Load in level data and create world
                        world_data = []
                        world_data = reset_level()
                        for row in range(ROWS):
                            r = [-1] * COLS
                            world_data.append(r)
                        with open(f'level{level}_data.csv', newline='') as csvfile:
                            reader = csv.reader(csvfile, delimiter=',')
                            for x, row in enumerate(reader):
                                for y, tile in enumerate(row):
                                    world_data[x][y] = int(tile)
                        world = World()
                        player, health_bar = world.process_data(world_data)

                        print(f"Correct answer: {medium_answers_list[current_question]}")
                        
                        answered_wrong.append(medium_questions_list[current_question])

                        level_complete = False

                    else:
                        # Display a message indicating that the answer is incorrect
                        draw_text("Sorry, Please Ty Again", font, "red", 250, 350)
                        pygame.display.flip()
                        pygame.time.wait(1000)
                        # Increment the number of incorrect answers
                        num_incorrect += 1
                        if num_incorrect >= 3:
                            user_input = ''
                            start_intro = True
                            bg_scroll = 0
                            world_data = reset_level()
                            user_score += 1
                            world_data = []
                            world_data = reset_level()
                            for row in range(ROWS):
                                r = [-1] * COLS
                                world_data.append(r)
                            with open(f'level{level}_data.csv', newline='') as csvfile:
                                reader = csv.reader(csvfile, delimiter=',')
                                for x, row in enumerate(reader):
                                    for y, tile in enumerate(row):
                                        world_data[x][y] = int(tile)
                            world = World()
                            player, health_bar = world.process_data(world_data)
                            level_complete = False
      elif level <= 8:
        while quiz:
            screen.blit(loading, (0,0))
            pygame.display.flip()
            pygame.time.wait(1000)
            quiz = False
        screen.blit(GBG, (0,0))
        text = medium_font.render(f"Question {current_question + 1}: {hard_questions_list[current_question]}", True, "white")
        screen.blit(text, (SCREEN_WIDTH//4, SCREEN_HEIGHT//4))

        # Draw the text box rectangle
        pygame.draw.rect(screen, "white", (text_box_x, text_box_y, text_box_width, text_box_height))

        # Render the user input as a text surface
        render_text(user_input,font, "black", text_box_x, text_box_y)

        # Display the user's score
        score_text = medium_font.render(f"Score: {user_score}", True, "white")
        screen.blit(score_text, (SCREEN_WIDTH//2, SCREEN_HEIGHT//2.3))

        # Display the number of incorrect answers
        incorrect_text = medium_font.render(f"Incorrect: {num_incorrect}", True, "white")
        screen.blit(incorrect_text, (SCREEN_WIDTH//3, SCREEN_HEIGHT//2.3))
        start_intro = True

        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                user_input = handle_text_box(event, user_input, text_box_color, text_box_x, text_box_y, text_box_width, text_box_height)
                if event.key == pygame.K_RETURN:
                    if check_answer(user_input, hard_answers_list[current_question]):
                        # Increment the user's score
                        start_intro = True
                        level += 1
                        bg_scroll = 0
                        world_data = reset_level()
                        user_score += 1

                        # Display a message indicating that the answer is correct
                        draw_text("You can go on Gamer", font, "green", 250, 350)
                        pygame.display.flip()
                        pygame.time.wait(1000)
                        print(f"User input: {user_input}")
                        print(f"Correct answer: {hard_answers_list[current_question]}")

                        if not easy_questions_list[current_question] in answered_wrong :
                          answered_correct.append(hard_questions_list[current_question])
                          print(f"Adding to list: {hard_questions_list[current_question]} {answered_correct.count}")

                        # Move on to the next question
                        current_question = random.randint(0,9)
                        user_input = ''
                        # Display the current question
                        screen.blit(GBG, (0,0))
                        text = font.render(f"Question {current_question + 1}: {hard_questions_list[current_question]}", True, (0, 0, 0))
                        screen.blit(text, (50, 50))
                        pygame.display.flip()
                        # Load in level data and create world
                        world_data = []
                        world_data = reset_level()
                        for row in range(ROWS):
                            r = [-1] * COLS
                            world_data.append(r)
                        with open(f'level{level}_data.csv', newline='') as csvfile:
                            reader = csv.reader(csvfile, delimiter=',')
                            for x, row in enumerate(reader):
                                for y, tile in enumerate(row):
                                    world_data[x][y] = int(tile)
                        world = World()
                        player, health_bar = world.process_data(world_data)

                        answered_wrong.append(hard_questions_list[current_question])

                        level_complete = False

                    else:
                        # Display a message indicating that the answer is incorrect
                        draw_text("Sorry, Please Ty Again", font, "red", 250, 350)
                        pygame.display.flip()
                        pygame.time.wait(1000)
                        # Increment the number of incorrect answers
                        num_incorrect += 1
                        if num_incorrect >= 3:
                            user_input = ''
                            start_intro = True
                            bg_scroll = 0
                            world_data = reset_level()
                            user_score += 1
                            world_data = []
                            world_data = reset_level()
                            for row in range(ROWS):
                                r = [-1] * COLS
                                world_data.append(r)
                            with open(f'level{level}_data.csv', newline='') as csvfile:
                                reader = csv.reader(csvfile, delimiter=',')
                                for x, row in enumerate(reader):
                                    for y, tile in enumerate(row):
                                        world_data[x][y] = int(tile)
                            world = World()
                            player, health_bar = world.process_data(world_data)
                            level_complete = False

      elif level == MAX_LEVELS  :   
        while game_over:
           screen.blit(pygame.Surface.black)
           draw_text("Game Ended", fontgame, "Green", text_x, text_y)  
           reset_game()  

           if home_button.draw(screen):
              game_over= False
              death_fade.fade_counter = 0
              start_intro = True
              bg_scroll = 0
              world_data = reset_level()
              #load in level data and create world
              with open(f'level{level}_data.csv', newline='') as csvfile:
               reader = csv.reader(csvfile, delimiter=',')
               for x, row in enumerate(reader):
                for y, tile in enumerate(row):
                  world_data[x][y] = int(tile)
              world = World()
              player, health_bar = world.process_data(world_data)
              start_game = False

                          

                            


                  

  else:
   screen_scroll = 0
   if death_fade.fade():
    if restart_button.draw(screen):
     death_fade.fade_counter = 0
     start_intro = True
     bg_scroll = 0
     world_data = reset_level()
     #load in level data and create world
     with open(f'level{level}_data.csv', newline='') as csvfile:
      reader = csv.reader(csvfile, delimiter=',')
      for x, row in enumerate(reader):
       for y, tile in enumerate(row):
        world_data[x][y] = int(tile)
     world = World()
     player, health_bar = world.process_data(world_data)

    


 for event in pygame.event.get():
  #quit game
  if event.type == pygame.QUIT:
   run = False
  #keyboard presses
  if event.type == pygame.KEYDOWN:
   if event.key == pygame.K_a:
    moving_left = True
   if event.key == pygame.K_d:
    moving_right = True
   if event.key == pygame.K_SPACE:
    shoot = True
   if event.key == pygame.K_w and player.alive:
    player.jump = True
    jump_fx.play()
   if event.key == pygame.K_ESCAPE:
     # Toggle game pause state
      game_paused = not game_paused
     
    


  #keyboard button released
  if event.type == pygame.KEYUP:
   if event.key == pygame.K_a:
    moving_left = False
   if event.key == pygame.K_d:
    moving_right = False
   if event.key == pygame.K_SPACE:
    shoot = False





 pygame.display.update()

if email != None and (len(answered_correct) > 0 or len(answered_wrong) > 0) :
  subject = "Game Results"
  body = body = "Here are the questions you answered correct! \n{} \n \n And here are the questions you answered wrong... \n{}".format('\n'.join(answered_correct), '\n'.join(answered_wrong))
  sender = "princegyamfi@ais.edu.gh"
  recipients = [email]
  password = "Neymar12345"


  def send_email(subject, body, sender, recipients, password):
      msg = MIMEText(body)
      msg['Subject'] = subject
      msg['From'] = sender
      msg['To'] = ', '.join(recipients)
      with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp_server:
        smtp_server.login(sender, password)
        smtp_server.sendmail(sender, recipients, msg.as_string())
      print("Message sent!")


  send_email(subject, body, sender, recipients, password)
  print(body)

pygame.quit()
   



  





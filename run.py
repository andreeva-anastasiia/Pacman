#!/usr/bin/env python
# coding: utf-8

# In[1]:


#!/usr/bin/env python
# coding: utf-8

# In[1]:

import pyglet
import pyfxr
cellw = 16   #TILEWIDTH
cellh= 16   #TILEHEIGHT
row = 36   #NROWS
col = 28  #NCOLS
w = col*cellw #SCREENWIDTH
h =row * cellh #SCREENHEIGHT = NROWS*TILEHEIGHT
screen = (w,h)
#SCREENSIZE = (SCREENWIDTH, SCREENHEIGHT)
#screen_color = (0, 0, 0)

#pacman_col = (255, 255, 0)

stop = 0#STOP = 0
up = 1 #UP = 1 #
down =-1 #DOWN = -1
left = 2 #LEFT = 2
right =-2 #RIGHT = -2





scattering_mode = 0
chasing_mode = 1
scared_mode = 2
respawning_mode = 3


pacman=0#PACMAN = 0
SCATTER = 0
CHASE = 1
FREIGHT = 2
SPAWN = 3
powerdot=4

blinky = 4
pinky = 15
inky = 6
clyde = 7

sue=16
funky=17

gold = 99
bomb = 98
teleport = 97

import numpy as np
import pygame
from pygame.locals import *
#from pacman import mypacman 
from nodes import NodeGroup,PelletGroup
#from ghost import GhostGroup
from vector import Vectors
from awards import Gold, Bomb, Teleport


from objects import Pacman,GhostGroup

from button import Button
player_images =[]
for i in range (1,5):
    player_images.append(pygame.transform.scale(pygame.image.load(f'assets/player_images/{i}.png'),(cellw/2,cellw/2)))


    
    
    
# Music/Sounds

pygame.mixer.init()
#music_start = pygame.mixer.music.load("assets/pacman_beginning.wav")
music_start = pygame.mixer.Sound("assets/pacman_beginning.wav")
eatghost_sound = pygame.mixer.Sound("assets/pacman_eatghost.wav")   
eatdot_sound = pygame.mixer.Sound( "assets/pacman_chomp.wav") 
death_sound = pygame.mixer.Sound( "assets/pacman_death.wav") 
powerdot_sound = pygame.mixer.Sound( "assets/pacman_intermission.wav") 
music_start.set_volume(0.5)
explosion = pyglet.media.StaticSource(pyfxr.explosion())            
class GameState:
    def __init__(self):
        self.lives = 0
        self.invalid_move = False
        self.total_pellets = 0
        self.collected_pellets = 0

class GameController(object):
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        self.screen = pygame.display.set_mode(screen, 0, 32)
        self.background = None
        self.clock = pygame.time.Clock()
        self.lives = 3
        self.level = 0
        self.won=False
        self.lost=False
        self.score = 0
        self.counter=0
        self.level_map=f'levels/{self.level}.txt'
        self.level_up=False
        self.timer=0
        self.sounds=True
        
        self.button = Button(image=pygame.image.load("assets/soundsoff.png"), pos=(20, 20), 
                                text_input="", font=pygame.font.Font('freesansbold.ttf', 10), base_color="red", hovering_color="White")
            

        
        self.ai=False
        self.gold = None
        self.gold_node = None
        self.bomb = None
        self.bomb_node = None
        self.teleport = None
        self.teleport_node = None
        
        self.explode=False
        self.telep=False
       
        
        self.font=pygame.font.Font('freesansbold.ttf', 20)
        self.newfont=pygame.font.Font("assets/font.ttf", 50)
        self.otherfont=pygame.font.Font("assets/font.ttf", 40)
    
    
    def show_levels(self):
        while True:
            self.screen.fill("black")
            mouse = pygame.mouse.get_pos()
            button1 = Button(image=pygame.image.load("assets/Play Rect.png"), pos=(w//2, 90), 
                                    text_input="LEVEL 1", font=pygame.font.Font("assets/font.ttf", 45), base_color="blue", hovering_color="White")
            button2= Button(image=pygame.image.load("assets/Options Rect.png"), pos=(w//2, 245), 
                                    text_input="LEVEL 2", font=pygame.font.Font("assets/font.ttf", 45), base_color="red", hovering_color="White")
            button3 = Button(image=pygame.image.load("assets/Options Rect.png"), pos=(w//2, 390), 
                                    text_input="LEVEL 3", font=pygame.font.Font("assets/font.ttf", 45), base_color="purple", hovering_color="White")
            button4 = Button(image=pygame.image.load("assets/Back Rect.png"), pos=(w//2, 525), 
                                    text_input="BACK", font=pygame.font.Font("assets/font.ttf", 20), base_color="red", hovering_color="White")
            for button in [button1, button2, button3,button4]:
                    button.changeColor(mouse)
                    button.update(self.screen)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit()
                    pygame.quit()
                    
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if button1.checkForInput(mouse):
                        self.startGame()
                            
                        while True:
                            self.update()

                    if button2.checkForInput(mouse):
                        self.level=1
                        #self.startGame()
                        
                        self.nextLevel()
                        while True:
                            self.update()
                    if button3.checkForInput(mouse):
                        self.level=2
                        #self.startGame()
                        
                        self.nextLevel()
                        while True:
                            self.update()        
                    if button4.checkForInput(mouse):
                        self.startMenu()


            pygame.display.update()
            
    def draw_misc(self):
        
        
        mouse = pygame.mouse.get_pos()
        self.button.changeColor(mouse)
        self.button.update(self.screen)
        
        
        
        score_text = self.font.render(f'Score:{self.score}',True,'white')
        self.screen.blit(score_text,(10,h-20))
        for ghost in self.ghosts:
            
                if ghost.mode.current_mode == FREIGHT :
                    pygame.draw.circle(self.screen,'yellow',(140,h-15),cellw*2/3)   #powerup is active
            #print("powerup")
        for i in range(self.lives):
            self.screen.blit(pygame.transform.scale(player_images[0],(cellw,cellh)),(w-180+i*40,h-20))
        if self.lost:
            self.screen.fill("black")
            text = self.otherfont.render("You LOST", True, "red")
            menu = text.get_rect(center=(w//2, h//2))
            self.screen.blit(text, menu)
            text1 = self.font.render("Press SPACE to return to MENU", True, "white")
            menu1 = text.get_rect(center=(w//2-20, h-25))
            self.screen.blit(text1, menu1)
            #print("lost")
        if self.level_up:
            self.screen.fill("black")
            text = self.otherfont.render("NEXT LEVEL", True, "white")
            menu = text.get_rect(center=(w//2, h//2))
            self.screen.blit(text, menu)
            text1 = self.font.render("PRESS SPACE TO CONTINUE", True, "white")
            menu1 = text.get_rect(center=(w//2+60, h-25))
            self.screen.blit(text1, menu1)
        if self.won:
            self.screen.fill("black")
            text = self.otherfont.render("YOU WON", True, "green")
            menu = text.get_rect(center=(w//2, h//2))
            self.screen.blit(text, menu)
            text1 = self.font.render("Press SPACE to return to MENU", True, "white")
            menu1 = text.get_rect(center=(w//2-20, h-25))
            self.screen.blit(text1, menu1)
            #print("won")
    
    
    
    def showEntities(self):
        self.pacman.visible = True
        self.ghosts.show()

    def end(self):
        self.pacman.visible = False
        self.ghosts.hide()
        
    def restartGame(self):
        self.won=False
        self.lost=False
        self.lives = 3
        self.level = 0
        self.level_map=f'levels/{self.level}.txt'
        self.score = 0
        
        self.startGame()   
        
    def nextLevel(self):
        #if self.sounds:
         #   music_start.set_volume(0.5)
          #  music_start.play(-1)
        
        self.gold = None
        self.bomb = None
        self.teleport = None
        self.level_up=False
        self.level_map=f'levels/{self.level}.txt'
        self.nodes = NodeGroup(self.level_map)
        if self.level ==1 :
            self.nodes.default_color='red'
        if self.level ==2 :
            self.nodes.default_color='purple'
        timer=0
        
        self.nodes.setPortalPair((0,17), (27,17))# change numbers to letters
        box = self.nodes.createHomeNodes(11.5, 14)
        self.nodes.connectHomeNodes(box, (12,14), left)
        self.nodes.connectHomeNodes(box, (15,14), right)
        self.pellets = PelletGroup(self.level_map)
        #self.pacman = mypacman(self.nodes.getNodeFromTiles(15, 26))
        self.pacman = Pacman(self.nodes.getNodeFromTiles(15, 26))
        self.ghosts = GhostGroup(self.nodes.getStartTempNode(), self.pacman ,self.level) 
        
        self.ghosts.blinky.initialNode(self.nodes.getNodeFromTiles(2+11.5, 3+14))
        self.ghosts.inky.initialNode(self.nodes.getNodeFromTiles(0+11.5, 3+14))
        self.ghosts.sue.initialNode(self.nodes.getNodeFromTiles(2+11.5, 3+14))
        if self.level==1:
            self.ghosts.clyde.initialNode(self.nodes.getNodeFromTiles(4+11.5, 3+14))
        self.ghosts.sue.initialNode(self.nodes.getNodeFromTiles(4+11.5, 3+14))
        if self.level==2:
            self.ghosts.funky.initialNode(self.nodes.getNodeFromTiles(2+11.5, 3+14))
            
        self.eatenPellets = []
        self.gold_initial_position = (9, 20)
        self.bomb_initial_position = (9, 14)
        self.teleport_initial_position = (15, 26)
        
        self.ghosts.setRespawnTarget(self.nodes.getNodeFromTiles(2+11.5, 3+14))
        
        self.nodes.denyHomeAccess(self.pacman)#!
        #self.nodes.denyHomeAccess(self.ghosts.sue)
        self.nodes.denyHomeAccessList(self.ghosts)
        self.nodes.denyAccessList(2+11.5, 3+14, left, self.ghosts)
        self.nodes.denyAccessList(2+11.5, 3+14, right, self.ghosts)
        
        self.nodes.denyAccessList(12, 14, up, self.ghosts)
        self.nodes.denyAccessList(15, 14, up, self.ghosts)
        self.nodes.denyAccessList(12, 26, up, self.ghosts)
        self.nodes.denyAccessList(15, 26, up, self.ghosts)
        
        #self.ghosts.blinky.gets_angry(self.counter)
        
    def resetLevel(self,level):
            
            
        self.gold = None
        self.bomb = None
        self.teleport = None
        
        self.level=level
        #self.pacman = mypacman(self.nodes.getNodeFromTiles(15, 26))
        self.pacman.reset()
        self.ghosts.reset()
        
            
    
        
    def setBackground(self):
        self.background = pygame.surface.Surface(screen).convert()
        self.background.fill('gray10')
        
    def startGame(self):
        
        
            
        self.setBackground()
        
        self.nodes = NodeGroup(self.level_map)
        self.nodes.setPortalPair((0,17), (27,17))# change numbers to letters
        box = self.nodes.createHomeNodes(11.5, 14)
        self.nodes.connectHomeNodes(box, (12,14), left)
        self.nodes.connectHomeNodes(box, (15,14), right)
        self.pellets = PelletGroup(self.level_map)
        
        self.pacman = Pacman(self.nodes.getNodeFromTiles(15, 26))
        
        self.ghosts = GhostGroup(self.nodes.getStartTempNode(), self.pacman )  
        
        
        self.ghosts.blinky.initialNode(self.nodes.getNodeFromTiles(1, 4))
        self.ghosts.pinky.initialNode(self.nodes.getNodeFromTiles(2+11.5, 3+14))
        self.ghosts.inky.initialNode(self.nodes.getNodeFromTiles(0+11.5, 3+14))
        self.ghosts.clyde.initialNode(self.nodes.getNodeFromTiles(4+11.5, 3+14))
        self.eatenPellets = []
        
        
        self.gold_initial_position = (9, 20)
        self.bomb_initial_position = (9, 14)
        self.teleport_initial_position = (15, 26)
        
        self.ghosts.setRespawnTarget(self.nodes.getNodeFromTiles(2+11.5, 3+14))
        
        self.nodes.denyHomeAccess(self.pacman)#!
        
        self.nodes.denyHomeAccessList(self.ghosts)
        self.nodes.denyAccessList(2+11.5, 3+14, left, self.ghosts)
        self.nodes.denyAccessList(2+11.5, 3+14, right, self.ghosts)
        
        
        self.nodes.denyAccessList(12, 14, up, self.ghosts)
        self.nodes.denyAccessList(15, 14, up, self.ghosts)
        self.nodes.denyAccessList(12, 26, up, self.ghosts)
        self.nodes.denyAccessList(15, 26, up, self.ghosts)
        
        
        
        

        
                    
                        

    def soundoff(self):
        self.sounds=False
       
        #music_start = pygame.mixer.music.load("assets/pacman_beginning.wav")
        #music_start = pygame.mixer.Sound("assets/pacman_beginning.wav")
        #eatghost_sound = pygame.mixer.Sound("assets/pacman_eatghost.wav")   
        #eatdot_sound = pygame.mixer.Sound( "assets/pacman_chomp.wav") 
        #death_sound = pygame.mixer.Sound( "assets/pacman_death.wav") 
        #powerdot_sound = pygame.mixer.Sound( "assets/pacman_intermission.wav")
        music_start.set_volume(0.0)
        eatghost_sound.set_volume(0.0)
        eatdot_sound.set_volume(0.0)
        death_sound.set_volume(0.0)
        powerdot_sound.set_volume(0.0)
        self.button = Button(image=pygame.image.load("assets/sound.png"), pos=(20, 20), 
                                text_input="", font=pygame.font.Font('freesansbold.ttf', 10), base_color="red", hovering_color="White")
            
    def soundon(self):   
        self.sounds=True
        
        music_start.set_volume(0.5)
        eatghost_sound.set_volume(0.7)
        eatdot_sound.set_volume(0.5)
        death_sound.set_volume(0.5)
        powerdot_sound.set_volume(0.5)
        self.button = Button(image=pygame.image.load("assets/soundsoff.png"), pos=(20, 20), 
                                text_input="", font=pygame.font.Font('freesansbold.ttf', 10), base_color="red", hovering_color="White")
            
    
    def updateScore(self, points):
        self.score += points        
    def update(self): #remove time later !
       # score_text = self.font.render(f'Score:{self.score}',True,'white')
        #self.screen.blit(score_text,(10,h-20))
        mouse = pygame.mouse.get_pos()
        self.button.changeColor(mouse)
        self.button.update(self.screen)
        text = self.font.render("sound", True, "white")
        #menu = text.get_rect(center=(100, 10))

          
        self.screen.blit(text,(100,100))
        
        time = self.clock.tick(30) / 1000.0 #dt self.clock.tick(120) / 1000.0
        delta_t = self.clock.tick(120) / 1000.0
        if self.counter < 19: #spped of eating my pacman 
            self.counter += 1
        else:
            self.counter=0
            
        self.pacman.update(time)  #remove time?
        self.pellets.update(time)
        self.checkEvents()
        self.eatDots()
        
        
        
        
        if self.gold is not None:
            self.gold.update(time)
        self.gettingGold()

        if self.bomb is not None:
            self.bomb.update(time)
        self.gettingBomb()

        if self.teleport is not None:
            self.teleport.update(time)
        self.gettingTeleport()
        
        
        self.ghosts.update(time)
        self.checkGhostEvents()
        
        self.render()
        self.get_frame()
        
            
            
        #print(self.level, "level")
        #print(self.ghosts.blinky.mode.current_mode,self.ghosts.inky.mode.current_mode,self.ghosts.pinky.mode.current_mode,self.ghosts.clyde.mode.current_mode)
        #print(self.pacman.position==game.ghosts.blinky.pacman.position,game.pacman.alive)
        #print(self.pacman.position)
        #print(self.pacman.target)
    def get_frame(self):
        raw_maze_data = []
        with open('map.txt', 'r') as f:
            for line in f:
                raw_maze_data.append(line.split())
        raw_maze_data = np.array(raw_maze_data)
        self.state = np.zeros(raw_maze_data.shape)
        for idx, values in enumerate(raw_maze_data):
            for id, value in enumerate(values):
                if value in ['9', '=', 'X']:
                    self.state[idx][id] = 1
        # for idx, pellet in enumerate(self.eatenPellets):
        #     x = int(pellet.position.x / 16)
        #     y = int(pellet.position.y / 16)
        #     self.state[y][x] = 2
        for idx, pellet in enumerate(self.pellets.pelletList):
            x = int(pellet.position.x / 16)
            y = int(pellet.position.y / 16)
            if pellet.name == 3:
                self.state[y][x] = 3
            else:
                self.state[y][x] = 4
        x = int(round(self.pacman.position.x / 16))
        y = int(round(self.pacman.position.y / 16))
        self.state[y][x] = 5
        assert self.state[y][x] != 1
        for ghost in enumerate(self.ghosts):
            x = int(round(ghost[1].position.x / 16))
            y = int(round(ghost[1].position.y / 16))
            if ghost[1].mode.current_mode is not FREIGHT and ghost[1].mode.current_mode is not SPAWN:
                self.state[y][x] = -6
            else:
                self.state[y][x] = 6
        # dist = math.sqrt((self.pacman_prev.x - x)**2 + (self.pacman_prev.y - x)**2)
        # if abs(self.pacman_prev.x - x) >= 16 or abs(self.pacman_prev.y - y) >= 16:
        #     self.pacman_prev = self.pacman.position
        #     print("move",self.pacman.position)

        return self.state[3:34, :]
    def perform_action(self, action):
        state = None
        invalid_move = False
        if not self.pacman.validDirection(action):
            invalid_move = True
        time = self.clock.tick(30) / 1000.0 #dt
        self.pacman.update(action=action)  #remove time?
        self.pellets.update(time)
        self.checkEvents()
        self.eatDots()
        self.checkGhostEvents()
        self.ghosts.update(time)
        self.render()
        state = self.get_frame()
        info = GameState()
        info.lives = self.lives
        info.invalid_move = invalid_move
        info.total_pellets = len(
            self.pellets.pelletList) + len(self.eatenPellets)
        info.collected_pellets = len(self.eatenPellets)
        return (state, self.score, self.lives == 0 or (self.pellets.isEmpty()), info)
    
    
    def eatDots(self):
        dot = self.pacman.collectObjectives(self.pellets.pelletList)
        #dot = self.pacman.eatDots(self.pellets.pelletList)
        if dot:
            if self.sounds:
                eatdot_sound.set_volume(0.5)

                eatdot_sound.play()
            self.pellets.numEaten += 1
            self.updateScore(dot.points)
            self.pellets.pelletList.remove(dot)
            #print("remain dots",len(self.pellets.pelletList))
            if len(self.pellets.pelletList) < 5:
                self.ghosts.blinky.gets_angry(self.counter)
            if dot.name == powerdot:
                
                self.ghosts.startScaring()
                
            if self.pellets.isEmpty():
            #if len(self.pellets.pelletList) < 235:
                #self.won=True
                self.level+=1
                self.end()
                if self.level <3:
                    if self.ai:
                        self.nextLevel()
                    else:
                        self.level_up=True
                else: 
                    if self.ai:
                        self.restartGame()
                    else:
                        self.won=True

    def checkGhostEvents(self):
        for ghost in self.ghosts:                        
            if self.pacman.collideGhost(ghost):
                if ghost.mode.current_mode is FREIGHT:
                    if self.sounds:
                        eatghost_sound.set_volume(0.7)
                        eatghost_sound.play()
                    
                    #ghost.visible = False
                    #self.ghosts.pinky.visible=False
                    self.updateScore(ghost.point)
                    self.nodes.allowHomeAccess(ghost)
                    ghost.startRespawning()    
                elif ghost.mode.current_mode is not SPAWN:
                     if self.pacman.alive:
                            if self.sounds:
                                death_sound.set_volume(0.5)
                                death_sound.play()
                            self.lives -=  1
                            self.pacman.die()
                            self.ghosts.hide()
                            if self.lives <= 0:
                                #here menu
                                if self.ai:
                                    self.restartGame() 
                                else:
                                    self.lost=True
                                
                            else:
                                 self.resetLevel(self.level)

                                    
    def gettingGold(self):
        if self.pellets.numEaten==20:
            if self.gold is None:
                self.gold = Gold(self.nodes.getNodeFromTiles(9, 20), self.level)
        if self.gold is not None:
            if self.pacman.collideCheck(self.gold):
                self.updateScore(self.gold.point)
                self.gold = None
            elif self.gold.destroy:
                self.gold = None
                     
    def nearestGhost(self):
        nearest_ghost = None
        min_distance = 600.0
        for ghost in self.ghosts:
            dist =Vectors.lenght(self.pacman.position - ghost.position)
            if dist < min_distance:
                nearest_ghost = ghost
                min_distance = dist
        return nearest_ghost
    
    def gettingBomb(self):
        if self.pellets.numEaten==70:
            if self.bomb is None:
                self.bomb = Bomb(self.nodes.getNodeFromTiles(9, 14), self.level)
        if self.bomb is not None:
            if self.pacman.collideCheck(self.bomb):
                ghost = self.nearestGhost()
                self.nodes.allowHomeAccess(ghost)
                ghost.mode.current_mode=SPAWN
                ghost.startRespawning()
                #self.bomb.image=pygame.transform.scale(pygame.image.load(f'assets/explode.jpeg'),(12.5*cellw,12.5*cellw))
                self.bomb.render(self.screen)
                self.explode=True
                self.bomb = None
                
            elif self.bomb.destroy:
                self.bomb = None

    # def gettingTeleport(self):
    #     if self.pellets.numEaten==5:
    #         if self.teleport is None:
    #             self.teleport = Teleport(self.nodes.getNodeFromTiles(15, 26), self.level)
    #     if self.teleport is not None:
    #         if self.pacman.collideCheck(self.teleport):
    #             new_place = self.nodes.getNodeFromTiles(1, 4)
    #             self.pacman.teleport(new_place)
    #             self.teleport = None
    #         elif self.teleport.destroy:
    #             self.teleport = None

    def findCorner(self):
        corners = [Vectors(16.0,64.0), Vectors(16.0,512.0)]
        dist_corner = [0.0,0.0]
        for i in range(len(corners)):
            min_distance = 600.0
            for ghost in self.ghosts:
                dist =Vectors.lenght(corners[i] - ghost.position)
                if dist < min_distance:
                    min_distance = dist
            dist_corner[i] = min_distance
        return dist_corner
            
    def gettingTeleport(self):
        if self.pellets.numEaten==50:
            if self.teleport is None:
                self.teleport = Teleport(self.nodes.getNodeFromTiles(15, 26), self.level)
        if self.teleport is not None:
            if self.pacman.collideCheck(self.teleport):
                if self.sounds:
                    explosion.play()
                self.telep=True
                dist_corner = self.findCorner()
                if dist_corner[0] < dist_corner[1]:
                    
                    new_place = self.nodes.getNodeFromTiles(1,32)
                elif dist_corner[1] < dist_corner[0]:
                    
                    new_place = self.nodes.getNodeFromTiles(1,4)
                self.pacman.teleport(new_place)
                self.teleport = None
            elif self.teleport.destroy:
                self.teleport = None

                
                                    
                                    
    def checkEvents(self):
        mouse = pygame.mouse.get_pos()
        for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.button.checkForInput(mouse):
                    if self.sounds:
                        self.soundoff()
                    else:
                        self.soundon()
            elif event.type == QUIT:
                exit()
                pygame.quit()
            elif self.level_up and event.type == KEYDOWN:
                if event.key == K_SPACE:
                    self.nextLevel()
            elif (self.won or self.lost) and event.type == KEYDOWN:
                if event.key == K_SPACE:
                    self.restartGame()
                    #here menu
                    if not self.ai:
                        self.startMenu()
                
                
    def choose_menu(self):
        while True:
            self.screen.fill("black")
            self.setBackground()
            
            mouse = pygame.mouse.get_pos()

            text = self.otherfont.render("CHOOSE MODE", True, "#b68f40")
            menu = text.get_rect(center=(w//2, 45))
            play_button = Button(image=pygame.image.load("assets/Play Rect.png"), pos=(w//2, 215), 
                                text_input="NORMAL", font=pygame.font.Font("assets/font.ttf", 55), base_color="purple", hovering_color="White")
            ai_button= Button(image=pygame.image.load("assets/Options Rect.png"), pos=(w//2, 365), 
                                text_input="AI", font=pygame.font.Font("assets/font.ttf", 55), base_color="purple", hovering_color="White")
            self.screen.blit(text, menu)

            for button in [play_button, ai_button]:
                button.changeColor(mouse)
                button.update(self.screen)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit()
                    pygame.quit()
                    
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if play_button.checkForInput(mouse):
                        self.music=music_start.play(-1)
                        self.startMenu()
                       
                        
                    
                    if ai_button.checkForInput(mouse):
                            self.soundoff()
                            self.ai=True
                            game.startGame()
                            while True:
                                game.update()
            
            pygame.display.update()
            
    def startMenu(self):
        while True:
            self.screen.fill("black")
            self.setBackground()
            
            mouse = pygame.mouse.get_pos()

            text = self.newfont.render("MAIN MENU", True, "#b68f40")
            menu = text.get_rect(center=(w//2, 45))

            play_button = Button(image=pygame.image.load("assets/Play Rect.png"), pos=(w//2, 215), 
                                text_input="PLAY", font=pygame.font.Font("assets/font.ttf", 55), base_color="orange", hovering_color="White")
            levels_button= Button(image=pygame.image.load("assets/Options Rect.png"), pos=(w//2, 365), 
                                text_input="LEVELS", font=pygame.font.Font("assets/font.ttf", 55), base_color="purple", hovering_color="White")
            quit_button = Button(image=pygame.image.load("assets/Quit Rect.png"), pos=(w//2, 515), 
                                text_input="QUIT", font=pygame.font.Font("assets/font.ttf", 55), base_color="red", hovering_color="White")

            self.screen.blit(text, menu)

            for button in [play_button, levels_button, quit_button]:
                button.changeColor(mouse)
                button.update(self.screen)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit()
                    pygame.quit()
                    
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if play_button.checkForInput(mouse):
                        self.startGame()
                        while True:
                            self.update()
                    
                    if levels_button.checkForInput(mouse):
                            self.show_levels()
                    if quit_button.checkForInput(mouse):
                        exit()
                        pygame.quit()
                        

            pygame.display.update()
    def render(self):
        self.screen.blit(self.background, (0, 0))
        self.nodes.render(self.screen,self.level_map)
        self.pellets.render(self.screen)
        self.pacman.draw(self.screen,self.counter)
        self.ghosts.render(self.screen)
        
        if self.gold is not None:
            self.gold.render(self.screen)
        
        if self.bomb is not None:
            self.bomb.render(self.screen)
        
        if self.teleport is not None:
            self.teleport.render(self.screen)
        expl=pygame.transform.scale(pygame.image.load(f'assets/explode.jpeg'),(3.5*cellw,2.5*cellw))
        tele=[]#
        telep=pygame.transform.scale(pygame.image.load(f'assets/telep.jpeg'),(1.5*cellw,1.5*cellw))
#        for i in range (0,5):
 #           tele.append(pygame.transform.scale(pygame.image.load(f'assets/teleport{i}.jpeg'),(2*cellw,2*cellw)))

        if self.telep:
            i=0
            
            while i<100:
                i+=1
                #self.screen.blit(tele[i%5], (15*cellw,26*cellw))
                self.screen.blit(telep, (16*cellw,26*cellw))  
                
            self.telep=False
                
        if self.explode:
            i=0
            if self.sounds:
                explosion.play()
            while i<60:
                i+=1
                self.screen.blit(expl, (9*cellw,13*cellw))
                
                    
                self.explode=False
        self.draw_misc()
        pygame.display.update()
        # Generate a random explosion sound
        

        # Play it
        
        
        
        
if __name__ == "__main__":
    game = GameController()
    pygame.display.set_caption("PAC-MAN")
    #here menu
    game.choose_menu()
    #game.startMenu()
    #game.startGame()
    #while True:
     #   game.update()
    


# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





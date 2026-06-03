import os
import math
import pygame
from pygame import Rect
from pygame.math import Vector2

os.environ['SDL_VIDEO_CENTERED'] = '1'

class GameItem():
    def __init__(self, state, position, tile):
        self.state = state
        self.status = "alive"
        self.position = position
        self.tile = tile
        self.orientation = 0

class Unit(GameItem):

    def __init__(self, state, position, tile):
        super().__init__(state, position, tile)
        self.weaponTarget = Vector2(0,0)
        self.lastBulletEpoch = -100
    

class Bullet(GameItem):
    def __init__(self, state,unit):
        super().__init__(state, unit.position, Vector2(2,1))
        self.unit = unit
        self.startPosition = unit.position
        self.endPosition = unit.weaponTarget

class GameState():

    def __init__(self):
        self.epoch = 0
        self.worldSize = Vector2(16,10)
        self.units = [
            Unit(self, Vector2(0,9), Vector2(1,0)),
            Unit(self, Vector2(6,3), Vector2(0,2)),
            Unit(self, Vector2(6,5), Vector2(0,2)),
            Unit(self, Vector2(13,3), Vector2(0,1)),
            Unit(self, Vector2(13,6), Vector2(0,1))
        ]
        self.ground = [
           [ Vector2(0,0), Vector2(0,1), Vector2(0,2),Vector2(0,3), Vector2(0,4), Vector2(0,5),Vector2(0,6), Vector2(0,7), Vector2(0,8),Vector2(0,9), Vector2(0,10), Vector2(0,11),Vector2(0,12), Vector2(0,13), Vector2(0,14), Vector2(0,15)],
           [ Vector2(1,0), Vector2(1,1), Vector2(1,2),Vector2(1,3), Vector2(1,4), Vector2(1,5),Vector2(1,6), Vector2(1,7), Vector2(1,8),Vector2(1,9), Vector2(1,10), Vector2(1,11),Vector2(1,12), Vector2(1,13), Vector2(1,14), Vector2(1,15)],
           [ Vector2(2,0), Vector2(2,1), Vector2(2,2),Vector2(2,3), Vector2(2,4), Vector2(2,5),Vector2(2,6), Vector2(2,7), Vector2(2,8),Vector2(2,9), Vector2(2,10), Vector2(2,11),Vector2(2,12), Vector2(2,13), Vector2(2,14), Vector2(2,15)],
           [ Vector2(3,0), Vector2(3,1), Vector2(3,2),Vector2(3,3), Vector2(3,4), Vector2(3,5),Vector2(3,6), Vector2(3,7), Vector2(3,8),Vector2(3,9), Vector2(3,10), Vector2(3,11),Vector2(3,12), Vector2(3,13), Vector2(3,14), Vector2(3,15)],
           [ Vector2(4,0), Vector2(4,1), Vector2(4,2),Vector2(4,3), Vector2(4,4), Vector2(4,5),Vector2(4,6), Vector2(4,7), Vector2(4,8),Vector2(4,9), Vector2(4,10), Vector2(4,11),Vector2(4,12), Vector2(4,13), Vector2(4,14), Vector2(4,15)],
           [ Vector2(5,0), Vector2(5,1), Vector2(5,2),Vector2(5,3), Vector2(5,4), Vector2(5,5),Vector2(5,6), Vector2(5,7), Vector2(5,8),Vector2(5,9), Vector2(5,10), Vector2(5,11),Vector2(5,12), Vector2(5,13), Vector2(5,14), Vector2(5,15)],
           [ Vector2(6,0), Vector2(6,1), Vector2(6,2),Vector2(6,3), Vector2(6,4), Vector2(6,5),Vector2(6,6), Vector2(6,7), Vector2(6,8),Vector2(6,9), Vector2(6,10), Vector2(6,11),Vector2(6,12), Vector2(6,13), Vector2(6,14), Vector2(6,15)],
           [ Vector2(7,0), Vector2(7,1), Vector2(7,2),Vector2(7,3), Vector2(7,4), Vector2(7,5),Vector2(7,6), Vector2(7,7), Vector2(7,8),Vector2(7,9), Vector2(7,10), Vector2(7,11),Vector2(7,12), Vector2(7,13), Vector2(7,14), Vector2(7,15)],
           [ Vector2(8,0), Vector2(8,1), Vector2(8,2),Vector2(8,3), Vector2(8,4), Vector2(8,5),Vector2(8,6), Vector2(8,7), Vector2(8,8),Vector2(8,9), Vector2(8,10), Vector2(8,11),Vector2(8,12), Vector2(8,13), Vector2(8,14), Vector2(8,15)],
           [ Vector2(9,0), Vector2(9,1), Vector2(9,2),Vector2(9,3), Vector2(9,4), Vector2(9,5),Vector2(9,6), Vector2(9,7), Vector2(9,8),Vector2(9,9), Vector2(9,10), Vector2(9,11),Vector2(9,12), Vector2(9,13), Vector2(9,14), Vector2(9,15)]
        ]
        self.walls = [
        [ None, None, None, None, None, None, None, None, None, Vector2(1,3), Vector2(1,1), Vector2(1,1), Vector2(1,1), Vector2(1,1), Vector2(1,1), Vector2(1,1)],
        [ None, None, None, None, None, None, None, None, None, Vector2(2,1), None, None, None, None, None, None],
        [ None, None, None, None, None, None, None, None, None, Vector2(2,1), None, None, Vector2(1,3), Vector2(1,1), Vector2(0,3), None],
        [ None, None, None, None, None, None, None, Vector2(1,1), Vector2(1,1), Vector2(3,3), None, None, Vector2(2,1), None, Vector2(2,1), None],
        [ None, None, None, None, None, None, None, None, None, None, None, None, Vector2(2,1), None, Vector2(2,1), None],
        [ None, None, None, None, None, None, None, Vector2(1,1), Vector2(1,1), Vector2(0,3), None, None, Vector2(2,1), None, Vector2(2,1), None],
        [ None, None, None, None, None, None, None, None, None, Vector2(2,1), None, None, Vector2(2,1), None, Vector2(2,1), None],
        [ None, None, None, None, None, None, None, None, None, Vector2(2,1), None, None, Vector2(2,3), Vector2(1,1), Vector2(3,3), None],
        [ None, None, None, None, None, None, None, None, None, Vector2(2,1), None, None, None, None, None, None],
        [ None, None, None, None, None, None, None, None, None, Vector2(2,3), Vector2(1,1), Vector2(1,1), Vector2(1,1), Vector2(1,1), Vector2(1,1), Vector2(1,1)]
        ]
        
        self.bullets = [
        ]

        self.bulletSpeed = 0.1
        self.bulletRange = 4
        self.bulletDelay = 10
     
    @property
    def worldWidth(self):
        return int(self.worldSize.x)

    @property
    def worldHeight(self):
        return int(self.worldSize.y)

    def isInside(self, position):
        return position.x >= 0 and position.x < self.worldWidth \
        and position.y >= 0 and position.y < self.worldHeight
    
    def findUnit(self,position):
        """
        Returns the index of the first unit at position, otherwise None.
        """
        for unit in self.units:
            if  int(unit.position.x) == int(position.x) \
            and int(unit.position.y) == int(position.y):
                return unit
        return None
    
    def findLiveUnit(self,position):
        """
        Returns the index of the first live unit at position, otherwise None.
        """
        unit = self.findUnit(position)
        if unit is None or unit.status != "alive":
            return None
        return unit   

class Command():
    def run(self):
        raise NotImplementedError()

class MoveCommand(Command):
    def __init__(self, state, unit, moveVector):
        self.state =state
        self.unit = unit
        self.moveVector =moveVector
    
    def run(self):
        unit =self.unit

        if unit.status != "alive":
            return
        
        if self.moveVector.x < 0: 
            unit.orientation = 90
        elif self.moveVector.x > 0: 
            unit.orientation = -90
        if self.moveVector.y < 0: 
            unit.orientation = 0
        elif self.moveVector.y > 0: 
            unit.orientation = 180

        newPos = self.unit.position + self.moveVector

        if not self.state.isInside(newPos):
            return

        if newPos.x <0 or newPos.x >= self.state.worldWidth \
        or newPos.y <0 or newPos.y >= self.state.worldHeight:
            return


        if not self.state.walls[int(newPos.y)][int(newPos.x)] is None:
            return


        unitIndex = self.state.findUnit(newPos)
        if not unitIndex is None:
            return

        unit.position = newPos

class  TargetCommand(Command):
    def __init__(self, state, unit, target):
        self.state =state
        self.unit = unit
        self.target = target

    def run(self):
        self.unit.weaponTarget = self.target

class ShootCommand(Command):
    def __init__(self, state, unit):
        self.state = state
        self.unit = unit

    def run(self):
        if self.unit.status != "alive":
            return
        if self.state.epoch-self.unit.lastBulletEpoch < self.state.bulletDelay:
            return
        self.unit.lastBulletEpoch = self.state.epoch
        self.state.bullets.append(Bullet(self.state, self.unit))

class MoveBulletCommand(Command):
    def __init__(self,state,bullet):
        self.state = state
        self.bullet = bullet

    def run(self):
        direction = (self.bullet.endPosition - self.bullet.startPosition).normalize()
        newPos = self.bullet.position + self.state.bulletSpeed * direction
        newCenterPos = newPos + Vector2(0.5,0.5)
        # If the bullet goes outside the world, destroy it
        if not self.state.isInside(newPos):
            self.bullet.status = "destroyed"
            return
        # If the bullet goes towards the target cell, destroy it
        if ((direction.x >= 0 and newPos.x >= self.bullet.endPosition.x) \
        or (direction.x < 0 and newPos.x <= self.bullet.endPosition.x)) \
        and ((direction.y >= 0 and newPos.y >= self.bullet.endPosition.y) \
        or (direction.y < 0 and newPos.y <= self.bullet.endPosition.y)):
            self.bullet.status = "destroyed"
            return
        # If the bullet is outside the allowed range, destroy it
        if newPos.distance_to(self.bullet.startPosition) > self.state.bulletRange:  
            self.bullet.status = "destroyed"
            return
        # If the bullet hits a unit, destroy the bullet and the unit 
        unit = self.state.findLiveUnit(newCenterPos)
        if not unit is None and unit != self.bullet.unit:
            self.bullet.status = "destroyed"
            unit.status = "destroyed"
            return
        # Nothing happends, continue bullet trajectory
        self.bullet.position = newPos

class DeletedDestroyedCommand(Command):
    def __init__(self, itemList):
        self.itemList = itemList

    def run(self):
        newList = [ item for item in self.itemList if item.status == "alive" ]
        self.itemList[:] = newList

class Layer():
    def __init__(self, ui, imageFile):
        self.ui = ui
        self.texture = pygame.image.load(imageFile)

    @property
    def cellWidth(self):
        return int(self.ui.cellSize.x)

    @property
    def cellHeight(self):
        return int(self.ui.cellSize.y) 


    def renderTile(self,surface,position,tile,angle=None):
        # Location on screen
        spritePoint = position.elementwise()*self.ui.cellSize
        
        # Texture
        texturePoint = tile.elementwise()*self.ui.cellSize
        textureRect = Rect(int(texturePoint.x), int(texturePoint.y), self.ui.cellWidth, self.ui.cellHeight)
        
        # Draw
        if angle is None:
            surface.blit(self.texture,spritePoint,textureRect)
        else:
            # Extract the tile in a surface
            textureTile = pygame.Surface((self.cellWidth,self.cellHeight),pygame.SRCALPHA)
            textureTile.blit(self.texture,(0,0),textureRect)
            # Rotate the surface with the tile
            rotatedTile = pygame.transform.rotate(textureTile,angle)
            # Compute the new coordinate on the screen, knowing that we rotate around the center of the tile
            spritePoint.x -= (rotatedTile.get_width() - textureTile.get_width()) // 2
            spritePoint.y -= (rotatedTile.get_height() - textureTile.get_height()) // 2
            # Render the rotatedTile
            surface.blit(rotatedTile,spritePoint)

    def render(self, surface):
        raise NotImplementedError()
        

class ArrayLayer(Layer):
    def __init__(self, ui, imageFile, gameState, array):
        super().__init__(ui, imageFile)
        self.gameState = gameState  
        self.array = array

    def render(self, surface):
        for y in range(self.gameState.worldHeight):
            for x in range(self.gameState.worldWidth):
                tile = self.array[y][x]
                if not tile is None:
                    self.renderTile(surface, Vector2(x,y), tile)


class UnitsLayer(Layer):
    def __init__(self, ui, imageFile, gameState, units):
        super().__init__(ui, imageFile)
        self.gameState = gameState  
        self.units = units

    def render(self, surface):
        for unit in self.units:
            self.renderTile(surface, unit.position,unit.tile, unit.orientation)
            if unit.status == "alive":
                size = unit.weaponTarget - unit.position
                angle = math.atan2(-size.x,-size.y) * 180 / math.pi
                self.renderTile(surface, unit.position,Vector2(0,6), angle)

class BulletsLayer(Layer):
    def __init__(self, ui, imageFile, gameState, bullets):
        super().__init__( ui, imageFile)
        self.gameState = gameState
        self.bullets = bullets

    def render(self, surface): 
        for bullet in self.bullets:
            if bullet.status == "alive":
                self.renderTile(surface, bullet.position, bullet.tile, bullet.orientation)
        
class ExplosionsLayer(Layer):
    def __init(self, ui, imagefile):
        super().__init(ui, imageFile)
        self.explosions = []
        self.maxFrameIndex = 27
    
    def add(self, position):
        self.explosions.append({
            'position': position,
            'frameIndex': 0
        })

    def unitDestroyed(self, unit):
        self.add(unit.position)

    def render(self,surface):
        for explosion in self.explosions:
            frameIndex = math.floor(explosion['frameIndex'])
            self.renderTile(surface, explosion['position'],Vector2(frameIndex,4))
            explosion['frameIndex'] += 0.5
        self.explosions = [ explosion for explosion in self.explosions if explosion['frameIndex'] <  self.maxFrameIndex]


class UserInterface():
    def __init__(self):

        pygame.init()
        self.gameState = GameState()
        self.cellSize = Vector2(64,64)
        windowSize = self.gameState.worldSize.elementwise() * self.cellSize
        
        self.tela = pygame.display.set_mode((int(windowSize.x), int(windowSize.y)))
        pygame.display.set_caption("Aprendendo pygame")

        self.layers = [
            ArrayLayer(self,"ground.png",self.gameState,self.gameState.ground),
            ArrayLayer(self,"units.png",self.gameState,self.gameState.walls),
            UnitsLayer(self,"units.png",self.gameState,self.gameState.units),
            BulletsLayer(self,"explosions.png", self.gameState, self.gameState.bullets) 
        ]
        self.commands = []
        self.playerUnit = self.gameState.units[0]
        self.clock = pygame.time.Clock()
        
        self.running = True
    @property
    def cellWidth(self):
        return int(self.cellSize.x)
    @property
    def cellHeight(self):
        return int(self.cellSize.y)
    def processInput(self):
        mouseClicked = False
        moveVector = Vector2()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                break
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                    break
                elif event.key == pygame.K_d:
                    moveVector.x = 1
                elif event.key == pygame.K_a:
                    moveVector.x = -1
                elif event.key == pygame.K_s:
                    moveVector.y = 1
                elif event.key == pygame.K_w:
                    moveVector.y = -1
            elif event.type == pygame.MOUSEBUTTONDOWN:
                    mouseClicked = True

        if moveVector.x != 0 or moveVector.y != 0:
            command = MoveCommand(self.gameState, self.playerUnit, moveVector)
            self.commands.append(command)
        
        
        mouse_pos = pygame.mouse.get_pos()
        targetCell = Vector2()
        targetCell.x = mouse_pos[0] / self.cellWidth - 0.5
        targetCell.y = mouse_pos[1] / self.cellHeight - 0.5
        command = TargetCommand(self.gameState, self.playerUnit,targetCell)
        self.commands.append(command)

        for unit in self.gameState.units:
            if unit != self.playerUnit:
                self.commands.append(TargetCommand(self.gameState, unit, self.playerUnit.position))
                distance = unit.position.distance_to(self.playerUnit.position)
                if distance <= self.gameState.bulletRange:
                    self.commands.append(ShootCommand(self.gameState, unit))
        if mouseClicked:
            self.commands.append(ShootCommand(self.gameState, self.playerUnit))

        for bullet in self.gameState.bullets:
            self.commands.append(
            MoveBulletCommand(self.gameState,bullet))

        self.commands.append(DeletedDestroyedCommand(self.gameState.bullets))

    def update(self):
        for command in self.commands:
            command.run()
        self.commands.clear()
        self.gameState.epoch += 1
    
    def render(self):
        self.tela.fill((0,0,0))

        for layer in self.layers:
            layer.render(self.tela)
        pygame.display.update()

    def run(self):
        while self.running:
            self.processInput()
            self.update()
            self.render()
            self.clock.tick(60)

userInterface = UserInterface()
userInterface.run()

pygame.quit()
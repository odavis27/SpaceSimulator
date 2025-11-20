from miscUtilityClasses import point
import pygame

MAXZOOM = 10000000000000000
class camera:
    def __init__(self,screen):
        self.zoom = 1
        self.camPos = (0,0)
        self.camVector = pygame.math.Vector2(0,0)
        self.screen = screen
    def moveTo(self,point):
        self.camPos = point
        self.camVector.x = point.x
        self.camVector.y = point.y
    def scaleRect(self,rect):
        initial_rect_style = False
        if type(rect) is pygame.rect.Rect:
            rect = [rect.x,rect.y,rect.width,rect.height]
            initial_rect_style = True
        rect = list(rect)
        rect[0]=rect[0]-self.camPos[0]
        rect[1]=rect[1]-self.camPos[1]
        initial_rect = rect
        rect = [i/self.zoom for i in rect]
        screen_width =  self.screen.get_width()
        screen_height = self.screen.get_height()
        #screen_center = self.screen
        # divide the distance from the center
        rect[0] = ((screen_width/2)-((screen_width/2)-initial_rect[0])/self.zoom)
        rect[1] = ((screen_height/2)-((screen_height/2)-initial_rect[1])/self.zoom)
        if initial_rect_style:
            rect = pygame.rect.Rect(rect[0],rect[1],rect[2],rect[3])
        return rect
    #def checkIfFits
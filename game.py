
import pytmx
import pyscroll
import pygame

from player import Player


class Game:

    def __init__(self):

        # creer la fenetre du jeu
        self.screen = pygame.display.set_mode((800 ,600))
        pygame.display.set_caption("pygamon")

        # charger la carte (tmx)
        tmx_data = pytmx.util_pygame.load_pygame('carte.tmx')
        map_data = pyscroll.data.TiledMapData(tmx_data)
        map_layer = pyscroll.orthographic.BufferedRenderer(map_data, self.screen.get_size())
        map_layer.zoom = 2



        # generer un joueur
        player_position = tmx_data.get_object_by_name("player")
        self.player = Player(player_position.x, player_position.y)

        # definir une liste qui va qui stocker les rectengles de colision
        self.walls = []

        for obj in tmx_data.objects:
            if obj.type == "collision":
                self.walls.append(pygame.Rect(obj.x, obj.y, obj.width, obj.height))

        # generer un joueur
        self.player = Player()

        # dessiner le  groupe de caques
        self.group = pyscroll.PyscrollGroup(map_layer=map_layer, default_layer=5)
        self.group.add(self.player)

       # definir le rect de collision pour entrer dans la maison


    def handle_input(self):
        pressed = pygame.key.get_pressed()

        if pressed[pygame.K_UP]:
            self.player.move_up
            self.change_animation('up')
        elif pressed[pygame.K_DOWN]:
            self.player.move_down
            self.change_animation('down')
        elif pressed[pygame.K_LEFT]:
            self.player.move_left
            self.change.animation('left')
        elif pressed[pygame.K_RIGHT]:
            self.player.move_right
            self.change.animation('right')

    def update(self):
        self.group.update()

        # verification colision
        for sprite in self.group.sprites():
            if sprite.feet.collidelist(self.walls) > -1:
                sprite.move_back

    def run(self):

        clock = pygame.time.Clock()

        # boucle du jeu
        running = True

        while running:

            self.player.save_lacation()
            self.handle_input()
            self.update()
            self.group.center(self.player.rect.center)
            self.group.draw(self.screen)
            pygame.display.flip()

            for event in pygame.event.get():
                    if event .type == pygame.QUIT:
                        running = False
            clock.tick(60)

        pygame.quit()

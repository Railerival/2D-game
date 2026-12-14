import pygame
import logging
import sys

from . import entity, game_settings, map, misc

logging.basicConfig(
    level = logging.DEBUG,
    filename = "main_log.log",
    filemode = "w", 
    format = "[%(asctime)s] %(levelname)s [%(name)s.%(funcName)s:%(lineno)d] %(message)s",
    datefmt = "%d/%b/%Y %H:%M:%S",
    stream = sys.stdout)

class Game:
    def __init__(self):
        _ = pygame.init()
        self.DISPLAY_SURF = pygame.display.set_mode(game_settings.WINDOW_SIZE)
        pygame.display.set_caption("Panacea")
        self.clock = pygame.time.Clock()
        self.current_map = "Villlage.tmx"
        self.camera_x = -200
        self.camera_y = -1300
        self.old_camera_x = 0
        self.old_camera_y = 0
        self.player = entity.Player()
        self.world_map = map.Map(self.camera_x, self.camera_y)
        self.world_map.load_map(self.current_map)
        self.collide : int

    def handle_keys(self) -> None:
        """Handles Keys - changes the offset and current player image"""
        key = pygame.key.get_pressed()
        if key[pygame.K_s] or key[pygame.K_DOWN]:
            self.camera_y -= self.player.entity_speed
            self.player.current_entity_img = self.player.entity_surf_down
            logging.info("`DOWN/S` key pressed")

        if key[pygame.K_w] or key[pygame.K_UP]:
            self.camera_y += self.player.entity_speed
            self.player.current_entity_img = self.player.entity_surf_up
            logging.info("`UP/W` key pressed")

        if key[pygame.K_d] or key[pygame.K_RIGHT]:
            self.camera_x -= self.player.entity_speed
            self.player.current_entity_img = self.player.entity_surf_right
            logging.info("`RIGHT/D` key pressed")

        if key[pygame.K_a] or key[pygame.K_LEFT]:
            self.camera_x += self.player.entity_speed
            self.player.current_entity_img = self.player.entity_surf_left
            logging.info("`LEFT/A` key pressed")

    def main(self) -> None:

        self.world_map.create_collision_rects(self.camera_x, self.camera_y)
        self.world_map.create_doors()

        while True:

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return

            self.old_camera_x = self.camera_x
            self.old_camera_y = self.camera_y

            self.handle_keys()

            del_x = -(self.camera_x - self.old_camera_x)
            del_y = -(self.camera_y - self.old_camera_y)

            self.player.player_hitbox_move(del_x, del_y)
            self.collide = self.player.hitbox.collidelist(self.world_map.collision_rects)
            for door_obj in self.world_map.door_list:
                if self.player.hitbox.colliderect(door_obj.door_rect):
                    logging.info(f"player collided with Door - {door_obj}")
                    door_event = True
                    self.player.reset_hit_box(del_x, del_y)
                    self.world_map.del_doors()
                    self.world_map.del_map_rect()
                    self.current_map = door_obj.target_map
                    self.world_map.load_map(self.current_map)
                    break
                else:
                    door_event = False
            else:
                self.player.reset_hit_box(del_x, del_y)
                
            if self.collide != -1:
                self.camera_x = self.old_camera_x
                self.camera_y = self.old_camera_y
            else:
                for index, rect in enumerate(self.world_map.collision_rects):
                    new_rect = rect.move(-del_x, -del_y)
                    self.world_map.collision_rects[index] = new_rect
                for door_obj in self.world_map.door_list:
                    door_obj.door_rect = door_obj.door_rect.move(-del_x, -del_y)

            self.world_map.draw_map(self.camera_x, self.camera_y, self.DISPLAY_SURF)
            self.DISPLAY_SURF.blit(self.player.current_entity_img, self.player.player_rect)

            misc.display_debug(f"(o_camx = {self.old_camera_x}, o_camy = {self.old_camera_y})")
            misc.display_debug(f"(camx = {self.camera_x}, camy = {self.camera_y})", y=35)
            misc.display_debug(f"collision {check=}", y=60)
            misc.display_debug("FPS = " + str(self.clock.tick(game_settings.FPS)), y=85)
            misc.display_debug("door_event = " + str(door_event), y=85)
            if door_event == True:
                misc.display_debug("door_evevnt = " + str(door_event), y=85)
                
            for rect in self.world_map.collision_rects:
                pygame.draw.rect(self.DISPLAY_SURF, (255, 0, 0), rect, 2)
            pygame.draw.rect(self.DISPLAY_SURF, (255, 0, 0), self.player.hitbox, 2)
            pygame.display.update()
            for door_obj in self.world_map.door_list:
                pygame.draw.rect(self.DISPLAY_SURF, (0, 0, 255), door_obj.door_rect, 2)
                

if __name__ == "__main__":
    game = Game()
    game.main()

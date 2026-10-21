import pygame
from Game import Game


class GameWindow:
    def __init__(self):
        pygame.init()
        self.screen_size = (1000, 800)
        self.screen = pygame.display.set_mode(self.screen_size, pygame.RESIZABLE)
        self.min_screen_size = (550, 550)

        self.running = False
        self.clock = pygame.time.Clock()

        self.grass_image = pygame.image.load("assets/grass.png")
        self.sand_image = pygame.image.load("assets/sand.png")
        self.wood_image = pygame.image.load("assets/wood.png")
        self.target_ball_image = pygame.image.load("assets/target_ball.png")
        self.player_1_ball_image = pygame.image.load("assets/player_1_ball.png")
        self.player_2_ball_image = pygame.image.load("assets/player_2_ball.png")
        self.hovered_square_overlay = pygame.image.load("assets/square_hover_overlay.png")

        self.player_1_turn_image = pygame.image.load("assets/player_1_turn.png")
        self.player_2_turn_image = pygame.image.load("assets/player_2_turn.png")
        self.player_1_turn_image = pygame.transform.scale(self.player_1_turn_image, (128, 10))
        self.player_2_turn_image = pygame.transform.scale(self.player_2_turn_image, (128, 10))

        self.hovered_square = None

        # set 32 pixel mode by default aka 32 pixels per square
        self.game_grid = Game()
        self.game_grid.start_game()
        self.grid_square_size_pxl = None
        self.game_grid_size_pxl = None
        self.game_grid_position = None

        self.player_area_size = None
        self.player_area_position = None

        self.player_turn_display_position = None

        self.set_size_and_position_values()

    def set_size_and_position_values(self) -> None:
        self.grid_square_size_pxl = 32
        self.game_grid_size_pxl = (self.game_grid.grid_size[0] * self.grid_square_size_pxl,
                                   self.game_grid.grid_size[1] * self.grid_square_size_pxl)
        self.game_grid_position = (self.screen_size[0] // 2 - self.game_grid_size_pxl[0] // 2,
                                   self.screen_size[1] // 2 - self.game_grid_size_pxl[1] // 2)

        self.player_area_size = (self.game_grid_size_pxl[0] + self.grid_square_size_pxl * 6,
                                 self.game_grid_size_pxl[1] + self.grid_square_size_pxl * 6)
        self.player_area_position = (self.game_grid_position[0] - self.grid_square_size_pxl * 3,
                                     self.game_grid_position[1] - self.grid_square_size_pxl * 3)
        
        self.player_turn_display_position = (self.player_area_position[0] + 3, self.player_area_position[1] + 3)


    def run(self):
        self.running = True
        while self.running:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        self.running = False
                    if event.type == pygame.VIDEORESIZE:
                        self.screen_size = event.size
                        # set a minimum of self.min_screen_size pixels per screen
                        if event.size[0] < self.min_screen_size[0] or event.size[1] < self.min_screen_size[1]:
                            self.screen_size = (max(event.size[0], self.min_screen_size[0]), max(event.size[1], self.min_screen_size[1]))
                            self.screen = pygame.display.set_mode(self.screen_size, pygame.RESIZABLE)
                        self.set_size_and_position_values()
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if event.button == 1:
                            if self.hovered_square and self.game_grid.status == "playing":
                                if (self.hovered_square[0] == 0 or self.hovered_square[0] == 12 or\
                                        self.hovered_square[1] == 0 or self.hovered_square[1] == 12):
                                    self.game_grid.set_ball(self.hovered_square)
                                    self.game_grid.throw_ball()
                    if event.type == pygame.MOUSEMOTION:
                        grid_rect = pygame.Rect(*self.game_grid_position, *self.game_grid_size_pxl)
                        if grid_rect.collidepoint(event.pos):
                            self.hovered_square = ((event.pos[0] - self.game_grid_position[0]) // self.grid_square_size_pxl,
                                                    (event.pos[1] - self.game_grid_position[1]) // self.grid_square_size_pxl)
                        else:
                            self.hovered_square = None


                # drawing the screen
                self.draw_background()
                self.draw_player_area()
                self.draw_player_turn_display()
                self.draw_game()

                # Game class events / checking for wins
                if self.game_grid.status == "player1 won" or self.game_grid.status == "player2 won" or self.game_grid.status == "draw":
                    self.show_game_end_screen()

                pygame.display.flip()
                self.clock.tick(60)

        pygame.quit()

    def draw_game(self) -> None:
        new_surface = pygame.Surface(self.game_grid_size_pxl)

        # draw grid lines
        for row in range(self.game_grid.grid_size[0]):
            for col in range(self.game_grid.grid_size[1]):
                new_surface.blit(self.sand_image, (row*self.grid_square_size_pxl, col*self.grid_square_size_pxl))

        if self.hovered_square is not None:
            new_surface.blit(self.hovered_square_overlay, (self.hovered_square[0] * self.grid_square_size_pxl, self.hovered_square[1] * self.grid_square_size_pxl))
                
        # draw spheres
        pos = (self.game_grid.target_ball.position[0] * self.grid_square_size_pxl,
               self.game_grid.target_ball.position[1] * self.grid_square_size_pxl)
        new_surface.blit(self.target_ball_image, pos)
        for ball in self.game_grid.player_balls:
            pos = (ball.position[0] * self.grid_square_size_pxl,
                   ball.position[1] * self.grid_square_size_pxl)
            if ball.owner == "player1":
                new_surface.blit(self.player_1_ball_image, pos)
            else:
                new_surface.blit(self.player_2_ball_image, pos)

        self.screen.blit(new_surface, self.game_grid_position)

    def draw_player_turn_display(self) -> None:
        if self.game_grid.turn == "player1":
            self.screen.blit(self.player_1_turn_image, self.player_turn_display_position)
        else:
            self.screen.blit(self.player_2_turn_image, self.player_turn_display_position)

    def draw_player_area(self) -> None:
        for x in range(0, self.player_area_size[0], 32):
            for y in range(0, self.player_area_size[1], 32):
                self.screen.blit(self.wood_image, (self.player_area_position[0] + x, self.player_area_position[1] + y))

    def draw_background(self) -> None:
        for x in range(0, self.screen_size[0], 32):
            for y in range(0, self.screen_size[1], 32):
                self.screen.blit(self.grass_image, (x,y))

    def show_game_end_screen(self) -> None:
        print(self.game_grid.status)




if __name__ == "__main__":
    gamewindow = GameWindow()
    gamewindow.run()

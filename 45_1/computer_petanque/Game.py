import random
import math

class Ball:
    def __init__(self, pos:tuple[int,int], owner:str|None):
        self.position = pos
        self.owner = owner

class Game:
    def __init__(self):
        self.grid_size = (13, 13)
        self.max_numer_of_turns = 20

        self.target_ball = Ball((0,0), None)
        self.player_balls : list[Ball] = []

        self.turn = None
        self.status = "stopped"
        self.count_turns = 0
        self.current_ball = None

    def start_game(self):
        self.set_target_sphere((random.randint(0, self.grid_size[0]-1), random.randint(0, self.grid_size[1]-1)))
        self.turn = "player1"
        self.status = "playing"

    def set_target_sphere(self, position:tuple[int,int]) -> None:
        self.target_ball.position = position

    def get_ball_positions(self) -> list[tuple[int,int]]:
        return [ball.position for ball in self.player_balls] + [self.target_ball.position]

    def set_ball(self, position:tuple[int,int]) -> None:
        if not (position[0] == 0 or position[0] == 12 or position[1] == 0 or position[1] == 12):
            raise Exception("The ball has to be placed at the border!")
        self.current_ball = Ball(position, self.turn)

    def throw_ball(self):
        if self.current_ball is None:
            raise Exception("No ball has been placed this turn yet!")

        # figure out which direction to throw
        angle = math.atan2(self.target_ball.position[1] - self.current_ball.position[1],
                           self.target_ball.position[0] - self.current_ball.position[0])
        if angle < 0: angle += math.pi*2
        if angle < math.pi/4 or 7*math.pi/4 <= angle:
            direction = (1,0)
        elif math.pi/4 <= angle < 3*math.pi/4:
            direction = (0,1)
        elif 3*math.pi/4 <= angle < 5*math.pi/4:
            direction = (-1, 0)
        elif 5*math.pi/4 <= angle < 7*math.pi/4:
            direction = (0, -1)

        # choose a random distance
        distance = random.randint(0,5)

        # choose random orthogonal
        extra_jump = (0,0)
        if random.getrandbits(1): # random true or false if it should jump orthogonal or not
            if direction[0] != 0:
                extra_jump = (0, random.choice([-1, 1]))
            else:
                extra_jump = (random.choice([-1, 1]), 0)

        # calc the final position after the throw
        final_pos = (self.current_ball.position[0] + direction[0] * distance + extra_jump[0],
                     self.current_ball.position[1] + direction[1] * distance + extra_jump[1])

        # push balls accordingly
        push_pos = final_pos
        self.current_ball.position = final_pos
        last_ball = self.current_ball
        self.player_balls.append(last_ball)
        for _ in range(15):
            for idx in range(len(self.player_balls)):
                if self.player_balls[idx] is not None and push_pos == self.player_balls[idx].position and last_ball != self.player_balls[idx]:
                    push_pos = (push_pos[0]+direction[0], push_pos[1]+direction[1])
                    # if ball is out of bounds delete it
                    if push_pos[0] < 0 or push_pos[0] > 12 or push_pos[1] < 0 or push_pos[1] > 12:
                        self.player_balls[idx] = None
                    else:
                        self.player_balls[idx].position = (self.player_balls[idx].position[0]+direction[0],
                                                           self.player_balls[idx].position[1]+direction[1])
                    last_ball = self.player_balls[idx]
                    break
            if push_pos == self.target_ball.position and last_ball != self.target_ball:
                push_pos = (push_pos[0]+direction[0], push_pos[1]+direction[1])
                self.target_ball.position = (self.target_ball.position[0]+direction[0], self.target_ball.position[1]+direction[1])
                last_ball = self.target_ball

        while None in self.player_balls:
            self.player_balls.remove(None)

        # in case the target ball falls or flies out of the grid
        if self.target_ball.position[0] < 0 or self.target_ball.position[0] > 12 or self.target_ball.position[1] < 0 or self.target_ball.position[1] > 12:
            self.target_ball_falls_off()

        # change player's turn
        self.turn = "player2" if self.turn == "player1" else "player1"
        self.count_turns += 1
        self.current_ball = None
        self.check_for_game_end()

    def check_for_game_end(self):
        if self.count_turns >= self.max_numer_of_turns:
            player1 = 0
            player2 = 0
            for ball in self.player_balls:
                if (abs(ball.position[0] - self.target_ball.position[0]) == 1 and ball.position[1] - self.target_ball.position[1] == 0) or\
                       (ball.position[0] - self.target_ball.position[0] == 0 and abs(ball.position[1] - self.target_ball.position[1]) == 1):
                    if ball.owner == "player1": player1 += 1
                    elif ball.owner == "player2": player2 += 1
            if player1 > player2:
                self.status = "player1 won"
            elif player2 > player1:
                self.status = "player2 won"
            else:
                self.status = "draw"

    def target_ball_falls_off(self):
        self.status = "draw"

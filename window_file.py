import sys
import pygame

pygame.init()


WIDTH, HEIGHT = 700,500
#WIN = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN)
WIN = pygame.display.set_mode((WIDTH,HEIGHT), pygame.FULLSCREEN)


pygame.display.set_caption("Pong")
pygame.mixer.init()
pygame.mixer.music.load(r"C:\Users\Lenovo\PycharmProjects\windowproject\paddle_hit_sound.mp3")
pygame.mixer.music.play(-1)

backGroundColor=pygame.Color("darkgreen")

FPS = 60

WHITE = (255, 255, 255)
#GREEN= (41,36,33)
red= (41, 36, 33)
darkgreen=(21,34,23)
PINK = (21,23,45)


PADDLE_WIDTH, PADDLE_HEIGHT = 20, 100
BALL_RADIUS = 7

SCORE_FONT = pygame.font.SysFont("comicsans", 36)
WINNING_SCORE = 12

class TEXT():
    def __init__(self, x, y, text):
        self.text = text
        self.rect = text.get_rect()
        self.rect.topleft = (x, y)
    def draw(self, surface):
        surface.blit(self.text, (self.rect.x, self.rect.y))
class Button():
	def __init__(self, x, y, image, scale):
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
				self.clicked = True
				action = True

		if pygame.mouse.get_pressed()[0] == 0:
			self.clicked = False

		#draw button on screen
		surface.blit(self.image, (self.rect.x, self.rect.y))

		return action

def display_winner_screen(win, winner_text,start_img,exit_button):
    replay_button = Button(WIDTH // 2 - 50, HEIGHT - 100, start_img, 0.4)
    #quit_button = Button(WIDTH // 2 - 80, HEIGHT - 200, exit_img, 0.4)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        win.fill(PINK)

        winner_display = SCORE_FONT.render(winner_text, 1, WHITE)
        replay_text = SCORE_FONT.render("Replay", 1, WHITE)

        win.blit(winner_display,(WIDTH // 2 - winner_display.get_width() // 2, HEIGHT // 2 - winner_display.get_height() // 2))


        if replay_button.draw(win):
            return True  # User wants to replay
        # Check for exit button click
        if exit_button.draw(win):
            pygame.quit()
            sys.exit()


        pygame.display.update()


class Paddle:
    COLOR = WHITE
    VEL = 4

    def __init__(self, x, y, width, height):
        self.x = self.original_x = x
        self.y = self.original_y = y
        self.width = width
        self.height = height

    def draw(self, win):
        pygame.draw.rect(win, self.COLOR, (self.x, self.y, self.width, self.height))

    def move(self, up=True):
        if up:
            self.y -= self.VEL
        else:
            self.y += self.VEL

    def reset(self):
        self.x = self.original_x
        self.y = self.original_y


class Ball:
    MAX_VEL = 5
    COLOR = WHITE
    def __init__(self, x, y, radius):
        self.x = self.original_x = x
        self.y = self.original_y = y
        self.radius = radius
        self.x_vel = self.MAX_VEL
        self.y_vel = 0

    def draw(self, win):
        pygame.draw.circle(win, self.COLOR, (self.x, self.y), self.radius)

    def move(self):
        self.x += self.x_vel
        self.y += self.y_vel

    def reset(self):
        self.x = self.original_x
        self.y = self.original_y
        self.y_vel = 0
        self.x_vel *= -1

def draw(win, paddles, ball, left_score, right_score, exit_button):
    win.fill(backGroundColor)  # Use the defined background color

    if exit_button.draw(WIN):
        print('Exit')

    left_score_text = SCORE_FONT.render(f"Meena Scr: {left_score}", 1, WHITE)
    right_score_text = SCORE_FONT.render(f"Zoro Scr: {right_score}", 1, WHITE)
    win.blit(left_score_text, (WIDTH // 4 - left_score_text.get_width() // 2, 20))
    win.blit(right_score_text, (WIDTH * (3 / 4) - right_score_text.get_width() // 2, 20))

    for paddle in paddles:
        paddle.draw(win)

    for i in range(10, HEIGHT, HEIGHT // 20):
        if i % 2 == 1:
            continue
        pygame.draw.rect(win, WHITE, (WIDTH // 2 - 5, i, 10, HEIGHT // 20))

    ball.draw(win)
    pygame.display.update()



def handle_collision(ball, left_paddle, right_paddle):
    if ball.y + ball.radius >= HEIGHT:
        ball.y_vel *= -1
    elif ball.y - ball.radius <= 0:
        ball.y_vel *= -1



    if ball.x_vel < 0:
        if ball.y >= left_paddle.y and ball.y <= left_paddle.y + left_paddle.height:
            if ball.x - ball.radius <= left_paddle.x + left_paddle.width:
                ball.x_vel *= -1



                middle_y = left_paddle.y + left_paddle.height / 2
                difference_in_y = middle_y - ball.y
                reduction_factor = (left_paddle.height / 2) / ball.MAX_VEL
                y_vel = difference_in_y / reduction_factor
                ball.y_vel = -1 * y_vel

    else:
        if ball.y >= right_paddle.y and ball.y <= right_paddle.y + right_paddle.height:
            if ball.x + ball.radius >= right_paddle.x:
                ball.x_vel *= -1



                middle_y = right_paddle.y + right_paddle.height / 2
                difference_in_y = middle_y - ball.y
                reduction_factor = (right_paddle.height / 2) / ball.MAX_VEL
                y_vel = difference_in_y / reduction_factor
                ball.y_vel = -1 * y_vel







def handle_paddle_movement(keys, left_paddle, right_paddle):
    if keys[pygame.K_w] and left_paddle.y - left_paddle.VEL >= 0:
        left_paddle.move(up=True)
    if keys[pygame.K_s] and left_paddle.y + left_paddle.VEL + left_paddle.height <= HEIGHT:
        left_paddle.move(up=False)

    if keys[pygame.K_UP] and right_paddle.y - right_paddle.VEL >= 0:
        right_paddle.move(up=True)
    if keys[pygame.K_DOWN] and right_paddle.y + right_paddle.VEL + right_paddle.height <= HEIGHT:
        right_paddle.move(up=False)


def main():
    run = True
    clock = pygame.time.Clock()

    left_paddle = Paddle(10, HEIGHT//2 - PADDLE_HEIGHT // 2, PADDLE_WIDTH, PADDLE_HEIGHT)
    right_paddle = Paddle(WIDTH - 20 - PADDLE_WIDTH, HEIGHT //2 - PADDLE_HEIGHT//2, PADDLE_WIDTH, PADDLE_HEIGHT)
    ball = Ball(WIDTH // 2, HEIGHT // 2, BALL_RADIUS)

    left_score = 0
    right_score = 0

    ##############################################
    #Buttons
    ##############################################
    # load button images
    start_img = pygame.image.load('start_btn.png').convert_alpha()
    exit_img = pygame.image.load('exit_btn.png').convert_alpha()
    help_img = pygame.image.load('help_1.jpg').convert_alpha()
    # create button instances
    start_button = Button(100, 450, start_img, 0.4)
    exit_button = Button(500, 450, exit_img, 0.5)
    help_button = Button(400, 450, help_img, 0.3)

    font = pygame.font.Font('freesansbold.ttf', 16)
    text = font.render('Use top down arrow keys for player 1', True, WHITE, red)
    help_text_1 = TEXT(50,100,text)

    text = font.render('Use W S keys for player 2', True, WHITE, red)
    help_text_2 = TEXT(50, 125, text)

    text = font.render('Press Start button to start the game', True, WHITE, red)
    help_text_3 = TEXT(50, 175, text)

    text = font.render('The goal for each player is to reach 11 points before opponent', True, WHITE, red)
    help_text_4 = TEXT(50, 200, text)

    text = font.render('player1=Meena and player2=Zoro', True, WHITE, red)
    help_text_5 = TEXT(50, 250, text)

    text = font.render('Press Exit button to end the game', True, WHITE, red)
    help_text_6 = TEXT(50, 275, text)

    #Only Start and Help buttons are displayed in the begining
    START_GAME = False
    SHOW_HELP = False

    in_winner_screen = False

    while run:

        clock.tick(FPS)

                # Only Start and Help buttons are displayed in the begining when start_game var set to false
        if START_GAME == False:
            pygame.mixer.music.pause()
            #setting the background color of window to black
            WIN.fill(PINK)
            #TIS IS TO GIVE TITLE NAME
            title_font = pygame.font.Font('freesansbold.ttf', 60)
            title_text = title_font.render('PONG  GAME', True, WHITE, red)
            title_x = WIDTH // 2 - title_text.get_width() // 2
            title_y = 50
            WIN.blit(title_text, (title_x, title_y))
            WIN.fill(red)
            WIN.blit(title_text, (title_x, title_y))

            #drawing the start button and also checking if mouse is clicked over that
            if start_button.draw(WIN):
                SHOW_HELP = False
                START_GAME = True
                print('Start')

            if help_button.draw(WIN):
                SHOW_HELP = True
                print('help')

            if SHOW_HELP:
                help_text_1.draw(WIN)
                help_text_2.draw(WIN)
                help_text_3.draw(WIN)
                help_text_4.draw(WIN)
                help_text_5.draw(WIN)
                help_text_6.draw(WIN)


            #this code is to display the window
            for i in range(10, HEIGHT, HEIGHT // 20):
                if i % 2 == 1:
                    continue
                pygame.draw.rect(WIN, red, (WIDTH // 2 - 5, i, 10, HEIGHT // 20))
            pygame.display.update()

        #All the elements in the game are diplayed when start_game variable set to true
        else:
            draw(WIN, [left_paddle, right_paddle], ball, left_score, right_score, exit_button)
            pygame.mixer.music.unpause()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                break
            if event.type == pygame.MOUSEBUTTONDOWN:
                if exit_button.draw(WIN):
                    run = False
                    break

        keys = pygame.key.get_pressed()
        handle_paddle_movement(keys, left_paddle, right_paddle)

        ball.move()
        handle_collision(ball, left_paddle, right_paddle)

        if ball.x < 0:
            right_score += 1
            ball.reset()
        elif ball.x > WIDTH:
            left_score += 1
            ball.reset()

        won = False
        if left_score >= WINNING_SCORE:
            won = True
            win_text = "Meena Won!"
        elif right_score >= WINNING_SCORE:
            won = True
            win_text = "Zoro Won!"

        if won:
            in_winner_screen = True
            text = SCORE_FONT.render(win_text, 1, red)
            WIN.blit(text, (WIDTH//2 - text.get_width() // 2, HEIGHT//2 - text.get_height()//2))
            pygame.display.update()
            pygame.time.delay(5000)
            ball.reset()
            left_paddle.reset()
            right_paddle.reset()
            left_score = 0
            right_score = 0

            replay = display_winner_screen(WIN, win_text,start_img,exit_button)

            pygame.mixer.music.pause()

            in_winner_screen = False  # Reset the flag after leaving the winner screen

            if replay:
                ball.reset()
                left_paddle.reset()
                right_paddle.reset()
                left_score = 0
                right_score = 0
                # Reset the game screen
                WIN.fill(backGroundColor)
                # Redraw the start and help buttons
                start_button.draw(WIN)
                help_button.draw(WIN)
                pygame.display.update()


    pygame.quit()


if __name__ == '__main__':
      main()
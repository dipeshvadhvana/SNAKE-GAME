import pygame
import random

pygame.init()

snake_block = 20
snake_speed = 12

black = (0, 0, 0)
green = (0, 255, 0)
red = (255, 0, 0)
yellow = (255, 255, 0)
grid_color = (40, 40, 40)

screen = pygame.display.set_mode((1000, 700))
pygame.display.set_caption("Advanced Snake Game by Dipesh")

clock = pygame.time.Clock()

font_style = pygame.font.SysFont("bahnschrift", 25)
score_font = pygame.font.SysFont("comicsansms", 40)

fullscreen = False


def toggle_fullscreen():
    global screen, fullscreen
    fullscreen = not fullscreen
    if fullscreen:
        screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    else:
        screen = pygame.display.set_mode((1000, 700))


def draw_grid():
    width, height = screen.get_size()
    for x in range(0, width, snake_block):
        pygame.draw.line(screen, grid_color, (x, 0), (x, height))
    for y in range(0, height, snake_block):
        pygame.draw.line(screen, grid_color, (0, y), (width, y))


def draw_snake(snake_list):
    for block in snake_list:
        pygame.draw.rect(screen, green, block)


def show_score(score):
    value = score_font.render("Score: " + str(score), True, yellow)
    screen.blit(value, [20, 20])


def message(text, y_offset=0):
    width, height = screen.get_size()
    msg = font_style.render(text, True, red)
    screen.blit(msg, [width // 6, height // 3 + y_offset])


def random_food():
    width, height = screen.get_size()
    return (
        random.randrange(0, width - snake_block, snake_block),
        random.randrange(0, height - snake_block, snake_block),
    )


def gameLoop():
    global screen

    while True:

        width, height = screen.get_size()

        x1 = width // 2
        y1 = height // 2

        x1 -= x1 % snake_block
        y1 -= y1 % snake_block

        x1_change = 0
        y1_change = 0

        snake_list = []
        snake_length = 1

        foodx, foody = random_food()

        game_over = False

        while not game_over:

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()

                if event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        quit()

                    if event.key == pygame.K_f:
                        toggle_fullscreen()

                    if event.key == pygame.K_LEFT and x1_change == 0:
                        x1_change = -snake_block
                        y1_change = 0

                    elif event.key == pygame.K_RIGHT and x1_change == 0:
                        x1_change = snake_block
                        y1_change = 0

                    elif event.key == pygame.K_UP and y1_change == 0:
                        y1_change = -snake_block
                        x1_change = 0

                    elif event.key == pygame.K_DOWN and y1_change == 0:
                        y1_change = snake_block
                        x1_change = 0

            x1 += x1_change
            y1 += y1_change

            width, height = screen.get_size()

            # Wall collision
            if x1 < 0 or x1 >= width or y1 < 0 or y1 >= height:
                game_over = True

            screen.fill(black)
            draw_grid()

            food_rect = pygame.Rect(foodx, foody, snake_block, snake_block)
            pygame.draw.rect(screen, red, food_rect)

            snake_head = pygame.Rect(x1, y1, snake_block, snake_block)
            snake_list.append(snake_head)

            if len(snake_list) > snake_length:
                del snake_list[0]

            # Self collision
            for block in snake_list[:-1]:
                if block.colliderect(snake_head):
                    game_over = True

            draw_snake(snake_list)
            show_score(snake_length - 1)

            pygame.display.update()

            if snake_head.colliderect(food_rect):
                foodx, foody = random_food()
                snake_length += 1

            clock.tick(snake_speed)

        # -----------------
        # GAME OVER SCREEN
        # -----------------
        waiting = True
        while waiting:
            screen.fill(black)
            message("GAME OVER")
            message("Press C to Play Again", 40)
            message("Press Q to Quit", 80)
            show_score(snake_length - 1)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        pygame.quit()
                        quit()
                    if event.key == pygame.K_c:
                        waiting = False  # Restart game


gameLoop()
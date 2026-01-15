import random
import pygame as pg

CELL = 20
GRID_W = 5
GRID_H = 5
UI_H = 40
SCREEN_W = GRID_W * CELL
SCREEN_H = GRID_H * CELL + UI_H
MOVE_MS = 120

BG = (255, 255, 255)
UI_BG = (255, 255, 255)
SNAKE = (0, 0, 0)
FOOD = (240, 90, 90)
TEXT = (0, 0, 0)
MUTED = (70, 70, 70)


def spawn_food(snake):
    while True:
        pos = (random.randrange(GRID_W), random.randrange(GRID_H))
        if pos not in snake:
            return pos


def reset_state():
    snake = [(GRID_W // 2, GRID_H // 2)]
    direction = (1, 0)
    pending = direction
    food = spawn_food(snake)
    score = 0
    return snake, direction, pending, food, score


def main():
    pg.init()
    screen = pg.display.set_mode((SCREEN_W, SCREEN_H))
    pg.display.set_caption("JeryGame001")
    clock = pg.time.Clock()
    font = pg.font.Font(None, 18)

    snake, direction, pending, food, score = reset_state()
    game_over = False
    move_accum = 0

    running = True
    while running:
        dt = clock.tick(60)
        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False
            elif event.type == pg.KEYDOWN:
                if event.key == pg.K_ESCAPE:
                    running = False
                elif event.key in (pg.K_UP, pg.K_DOWN, pg.K_LEFT, pg.K_RIGHT):
                    if event.key == pg.K_UP:
                        candidate = (0, -1)
                    elif event.key == pg.K_DOWN:
                        candidate = (0, 1)
                    elif event.key == pg.K_LEFT:
                        candidate = (-1, 0)
                    else:
                        candidate = (1, 0)
                    if (candidate[0] + direction[0], candidate[1] + direction[1]) != (0, 0):
                        pending = candidate
                elif game_over and event.key in (pg.K_r, pg.K_SPACE):
                    snake, direction, pending, food, score = reset_state()
                    game_over = False
                    move_accum = 0

        if not game_over:
            move_accum += dt
            while move_accum >= MOVE_MS:
                move_accum -= MOVE_MS
                direction = pending
                head_x, head_y = snake[0]
                new_head = (head_x + direction[0], head_y + direction[1])

                if (
                    new_head[0] < 0
                    or new_head[0] >= GRID_W
                    or new_head[1] < 0
                    or new_head[1] >= GRID_H
                    or new_head in snake
                ):
                    game_over = True
                    break

                snake.insert(0, new_head)
                if new_head == food:
                    score += 1
                    food = spawn_food(snake)
                else:
                    snake.pop()

        screen.fill(BG)

        pg.draw.rect(screen, UI_BG, pg.Rect(0, 0, SCREEN_W, UI_H))
        score_text = font.render(f"Score: {score}", True, TEXT)
        screen.blit(score_text, (10, 10))
        author_text = font.render("Author: JeryGame001", True, MUTED)
        author_rect = author_text.get_rect(topright=(SCREEN_W - 10, 10))
        screen.blit(author_text, author_rect)

        fx, fy = food
        pg.draw.rect(
            screen,
            FOOD,
            pg.Rect(fx * CELL, fy * CELL + UI_H, CELL, CELL),
        )

        for x, y in snake:
            pg.draw.rect(
                screen,
                SNAKE,
                pg.Rect(x * CELL, y * CELL + UI_H, CELL, CELL),
            )

        if game_over:
            msg = "Game Over - Press R or Space"
            text = font.render(msg, True, TEXT)
            rect = text.get_rect(center=(SCREEN_W // 2, UI_H + (GRID_H * CELL) // 2))
            screen.blit(text, rect)

        pg.display.flip()

    pg.quit()


if __name__ == "__main__":
    main()

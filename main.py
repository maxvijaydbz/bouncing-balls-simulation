import pygame
import random
import math

# ---------- CONFIG ----------
WIDTH, HEIGHT = 600, 600
FPS = 60

CIRCLE_RADIUS = 250
BALL_RADIUS = 6
BALL_SPEED = 3
MAX_BALLS = 250  # safety limit

BG_COLOR = (10, 10, 10)
CIRCLE_COLOR = (200, 200, 200)
BALL_COLOR = (0, 200, 255)
# ----------------------------

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

CENTER = (WIDTH // 2, HEIGHT // 2)

balls = []

# ---------- BALL CLASS ----------
class Ball:
    def __init__(self, x, y):
        angle = random.uniform(0, 2 * math.pi)
        self.x = x
        self.y = y
        self.vx = math.cos(angle) * BALL_SPEED
        self.vy = math.sin(angle) * BALL_SPEED

    def move(self):
        self.x += self.vx
        self.y += self.vy

        # Bounce off circular wall
        dx = self.x - CENTER[0]
        dy = self.y - CENTER[1]
        distance = math.sqrt(dx * dx + dy * dy)

        if distance + BALL_RADIUS >= CIRCLE_RADIUS:
            normal_x = dx / distance
            normal_y = dy / distance

            dot = self.vx * normal_x + self.vy * normal_y
            self.vx -= 2 * dot * normal_x
            self.vy -= 2 * dot * normal_y

    def draw(self):
        pygame.draw.circle(screen, BALL_COLOR, (int(self.x), int(self.y)), BALL_RADIUS)

# ---------- COLLISION ----------
def balls_collide(b1, b2):
    dx = b1.x - b2.x
    dy = b1.y - b2.y
    distance = math.sqrt(dx * dx + dy * dy)
    return distance < BALL_RADIUS * 2

# ---------- INITIAL BALLS ----------
balls.append(Ball(CENTER[0] - 20, CENTER[1]))
balls.append(Ball(CENTER[0] + 20, CENTER[1]))

# ---------- MAIN LOOP ----------
running = True
while running:
    clock.tick(FPS)
    screen.fill(BG_COLOR)

    pygame.draw.circle(screen, CIRCLE_COLOR, CENTER, CIRCLE_RADIUS, 2)

    # Move balls
    for ball in balls:
        ball.move()

    # Collision & spawn
    new_balls = []
    if len(balls) < MAX_BALLS:
        for i in range(len(balls)):
            for j in range(i + 1, len(balls)):
                if balls_collide(balls[i], balls[j]):
                    new_balls.append(Ball(
                        (balls[i].x + balls[j].x) / 2,
                        (balls[i].y + balls[j].y) / 2
                    ))
                    break

    balls.extend(new_balls)

    # Draw balls
    for ball in balls:
        ball.draw()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.flip()

pygame.quit()

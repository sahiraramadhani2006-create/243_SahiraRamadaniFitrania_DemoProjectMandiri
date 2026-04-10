import pygame
import sys
import random

#INISIALISASI
pygame.init()

WIDTH = 800
HEIGHT = 600

FPS = 60
LANE_X = [100, 400, 700]

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Game Tangkap Mutiara")
clock = pygame.time.Clock()

background_img = pygame.image.load("Dasar Laut.png")
pemain_img = pygame.image.load("Kapal selam.png")
musuh_img = pygame.image.load("Ikan hiu.png")
item_img = pygame.image.load("Mutiara.png")

font = pygame.font.SysFont("timesnewroman", 30, bold=True)
big_font = pygame.font.SysFont("timesnewroman", 70, bold=True)

backgorund_img = pygame.transform.scale(background_img, (WIDTH, HEIGHT))
pemain_img = pygame.transform.scale(pemain_img, (70, 100))
musuh_img = pygame.transform.scale(musuh_img, (80, 100))
item_img = pygame.transform.scale(item_img, (50, 50))

# Kelas Induk (Inheritance)
class Laut:
    def __init__(self, x, y, image, speed):
        self.x = x
        self.y = y
        self.image = image
        self.speed = speed

    def draw(self):
        screen.blit(self.image, (self.x, self.y))

# Kelas Pemain
class KapalSelam(Laut):
    def move(self, keys):
        if keys[pygame.K_LEFT] and self.x > 50:
            self.x -= self.speed
        if keys[pygame.K_RIGHT] and self.x < 680:
            self.x += self.speed

# Kelas Musuh dan Item
class BendaJatuh(Laut):
    def fall(self):
        self.y += self.speed
        if self.y > HEIGHT:
            self.reset_pos()

    def reset_pos(self):
        self.x = random.choice(LANE_X)
        self.y = random.randint(-600, -100)

#OBJEK
pemain = KapalSelam(365, 480, pemain_img, 8)

# List untuk banyak musuh dan item
IkanHiu = [BendaJatuh(random.choice(LANE_X), random.randint(-600, -100), musuh_img, 5) for _ in range(3)]
Mutiara = [BendaJatuh(random.choice(LANE_X), random.randint(-800, -200), item_img, 4) for _ in range(4)]

score = 0
game_over = False
bg_y = 0

def reset_game():
    global score, game_over, bg_y
    score = 0
    game_over = False
    pemain.x = 365
    for I in IkanHiu: I.reset_pos()
    for M in Mutiara: M.reset_pos()

running = True
while running:
    clock.tick(FPS)

    screen.blit(backgorund_img, (0, bg_y))
    screen.blit(backgorund_img, (0, bg_y - HEIGHT))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and game_over:
            if event.key == pygame.K_RETURN:
                reset_game()

    if not game_over:
        bg_y = (bg_y + 2) % HEIGHT
        keys = pygame.key.get_pressed()
        pemain.move(keys)

        player_rect = pygame.Rect(pemain.x + 15, pemain.y + 15, 40, 70)

        for musuh in IkanHiu:
            musuh.fall()
            shark_rect = pygame.Rect(musuh.x + 15, musuh.y + 15, 50, 70)
            if player_rect.colliderect(shark_rect):
                game_over = True
            musuh.draw()

        for item in Mutiara:
            item.fall()
            pearl_rect = pygame.Rect(item.x, item.y, 50, 50)
            if player_rect.colliderect(pearl_rect):
                score += 25
                item.reset_pos()
            item.draw()

        pemain.draw()

    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (20, 20))

    if game_over:
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))

        msg = big_font.render("HANCUR!", True, (255, 50, 50))
        retry = font.render("TEKAN [ ENTER ] UNTUK MAIN LAGI", True, (255, 255, 255))

        screen.blit(msg, msg_rect := msg.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 50)))
        screen.blit(retry, retry_rect := retry.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 50)))

    pygame.display.update()

pygame.quit()
sys.exit()
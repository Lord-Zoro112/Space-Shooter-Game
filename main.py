import pygame
import random
import time
pygame.font.init()

WIDTH , HEIGHT = 1000 , 800 
WIN = pygame.display.set_mode((WIDTH , HEIGHT))
pygame.display.set_caption("Space Shooter")

BG =  pygame.transform.scale(pygame.image.load("C:/Users/Jit/Downloads/wp3837763.jpg"), (WIDTH , HEIGHT))

PLAYER_WIDTH = 40
PLAYER_HEIGHT = 60
PLAYER_VEL = 5
STAR_WIDTH = 10
STAR_HEIGHT = 20
STAR_VEL = 3
FONT = pygame.font.SysFont("comicsans", 30)



def draw(player, elapsed_time, stars):
    WIN.blit(BG, (0, 0))

    pygame.draw.rect(WIN, "red", player)
    for star in stars :
        pygame.draw.rect(WIN, "white", star)
    time_text = FONT.render(f"Time: {round(elapsed_time)}s", 1 , "yellow")
    WIN.blit(time_text, (20, 20))
    pygame.display.update()

def main():
    
    player = pygame.Rect(200, HEIGHT-PLAYER_HEIGHT, PLAYER_WIDTH, PLAYER_WIDTH)
    clock = pygame.time.Clock()
    start_time = time.time()
    elapsed_time = 0
    run = True
    
    star_add_increment = 2000
    star_count = 0

    stars = []
    hit = False

    while run:
        star_count += clock.tick(120)
        
        
        if star_count > star_add_increment:
            for _ in range(5):
                star_x = random.randint(0 , WIDTH-STAR_WIDTH)
                star = pygame.Rect(star_x, -STAR_HEIGHT, STAR_WIDTH, STAR_HEIGHT)
                stars.append(star)
            star_add_increment = max(200, star_add_increment-50)
            star_count = 0

        elapsed_time = time.time() - start_time
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                break
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player.x - PLAYER_VEL >= 0:
            player.x -= PLAYER_VEL
        if keys[pygame.K_RIGHT] and player.x + PLAYER_VEL + PLAYER_WIDTH <= WIDTH:
            player.x += PLAYER_VEL  
        for star in stars[:]:
            star.y += STAR_VEL
            if star.y > HEIGHT:
                stars.remove(star)
            elif star.y + STAR_HEIGHT >= player.y and star.colliderect(player):
                stars.remove(star)
                hit = True
                break
            if hit:
                lost_text = FONT.render("You Lost!", 1, "yellow")
                WIN.blit(lost_text, (WIDTH/2 - lost_text.get_width()/2,HEIGHT/2 - lost_text.get_height()/2))
                pygame.display.update()
                pygame.time.delay(4000)
                break 




        draw(player, elapsed_time, stars)        
    pygame.quit()            

if __name__ == "__main__":
    main()

import pygame 

# Inicialización de pygame
pygame.init()

# Creación de la ventana
screen = pygame.display.set_mode((900, 800))

# Tiempo del juego
clock = pygame.time.Clock()

def main():
    # Variable bandera para control del juego
    running = 1
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = 0
        screen.fill("purple")
        pygame.display.flip()
        

if __name__ == "__main__":
    main()
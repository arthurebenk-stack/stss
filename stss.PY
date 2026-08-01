import sys
import random
import pygame

pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

COLOR_BACKGROUND = (50, 50, 50)
COLOR_ROAD_LINES = (255, 255, 255)
COLOR_GRASS = (34, 139, 34)
COLOR_LIGHT_HOUSING = (30, 30, 30)

EVENT_BOUNDARY_REACHED = pygame.USEREVENT + 1


class Car(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.width = 60
        self.height = 30
        
        self.color_palette = [
            (255, 0, 0),
            (0, 0, 255),
            (255, 165, 0),
            (255, 0, 255),
            (0, 255, 255),
            (255, 215, 0)
        ]
        
        self.image = pygame.Surface((self.width, self.height))
        self.color = (0, 180, 255)
        self.image.fill(self.color)
        
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.velocity_x = 5

    def update(self):
        self.rect.x += self.velocity_x
        
        if self.rect.left > SCREEN_WIDTH:
            pygame.event.post(pygame.event.Event(EVENT_BOUNDARY_REACHED))
            self.rect.right = 0

    def change_color(self):
        self.color = random.choice(self.color_palette)
        self.image.fill(self.color)


class TrafficLight:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.states = ["GREEN", "YELLOW", "RED"]
        self.current_state_index = 0
        
        self.width = 40
        self.height = 100
        self.bulb_radius = 12

    def get_state(self):
        return self.states[self.current_state_index]

    def cycle_state(self):
        self.current_state_index = (self.current_state_index + 1) % len(self.states)

    def draw(self, surface):
        housing_rect = pygame.Rect(self.x, self.y, self.width, self.height)
        pygame.draw.rect(surface, COLOR_LIGHT_HOUSING, housing_rect, border_radius=5)
        
        red_center = (self.x + self.width // 2, self.y + 20)
        yellow_center = (self.x + self.width // 2, self.y + 50)
        green_center = (self.x + self.width // 2, self.y + 80)
        
        c_red = (255, 0, 0) if self.get_state() == "RED" else (80, 0, 0)
        c_yellow = (255, 255, 0) if self.get_state() == "YELLOW" else (80, 80, 0)
        c_green = (0, 255, 0) if self.get_state() == "GREEN" else (0, 80, 0)
        
        pygame.draw.circle(surface, c_red, red_center, self.bulb_radius)
        pygame.draw.circle(surface, c_yellow, yellow_center, self.bulb_radius)
        pygame.draw.circle(surface, c_green, green_center, self.bulb_radius)


def draw_environment(surface):
    surface.fill(COLOR_GRASS)
    
    road_rect = pygame.Rect(0, SCREEN_HEIGHT // 2 - 75, SCREEN_WIDTH, 150)
    pygame.draw.rect(surface, COLOR_BACKGROUND, road_rect)
    
    for x in range(0, SCREEN_WIDTH, 40):
        pygame.draw.line(surface, COLOR_ROAD_LINES, (x, SCREEN_HEIGHT // 2), (x + 20, SCREEN_HEIGHT // 2), 3)


def main():
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Smart Traffic Signal Simulator")
    clock = pygame.time.Clock()

    traffic_light = TrafficLight(x=600, y=100)
    
    car = Car(x=10, y=SCREEN_HEIGHT // 2 + 10)
    car_group = pygame.sprite.Group()
    car_group.add(car)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == EVENT_BOUNDARY_REACHED:
                car.change_color()
                traffic_light.cycle_state()

        if traffic_light.get_state() != "RED":
            car_group.update()

        draw_environment(screen)
        traffic_light.draw(screen)
        car_group.draw(screen)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()

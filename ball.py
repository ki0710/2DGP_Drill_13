from pico2d import load_image, get_canvas_width, get_canvas_height, clamp
import random
import common

class Ball:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.image = load_image('ball21x21.png')
        self.radius = 21

    def draw(self):
        # 스크롤 적용
        sx = self.x - common.court.window_left
        sy = self.y - common.court.window_bottom
        self.image.draw(sx, sy)

    def update(self):
        pass

    def get_bb(self):
        return self.x - self.radius, self.y - self.radius, \
               self.x + self.radius, self.y + self.radius

    def handle_collision(self, group, other):
        pass

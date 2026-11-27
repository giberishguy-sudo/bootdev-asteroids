import random
from circleshape import *
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
	def __init__(self, x: float, y: float, radius: float):
		super().__init__(x, y, radius)
	def draw(self, screen) -> None:
		pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
	def update(self, dt: float) -> None:
		self.position += self.velocity * dt
	def split(self):
		self.kill()
		if self.radius <= ASTEROID_MIN_RADIUS:
			return
		log_event("asteroid_split")
		angle = random.uniform(20, 50)
		astr1 = Asteroid(self.position.x, self.position.y, self.radius - ASTEROID_MIN_RADIUS)
		astr2 = Asteroid(self.position.x, self.position.y, self.radius - ASTEROID_MIN_RADIUS)
		astr1.velocity = self.velocity.rotate(angle) * 1.2
		astr2.velocity = self.velocity.rotate(-angle) * 1.2
		

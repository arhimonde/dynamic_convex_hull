import pygame
import numpy as np
import sys
import math
import time
from dynamic_hull import DynamicHullManager

class Canvas:
    def __init__(self, width=1024, height=768):
        pygame.init()
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Dynamic Convex Hull Prototype")
        
        # Dark mode theme colors
        self.bg_color = (25, 25, 30)
        self.point_color = (255, 255, 255)
        self.hull_color = (57, 255, 20) # Neon Green
        self.hud_color = (200, 255, 255) # Cyan-ish HUD text
        self.point_radius = 4
        
        self.clock = pygame.time.Clock()
        
        # Initialize the backend logic manager
        self.manager = DynamicHullManager()
        self.last_op_time = 0.0
        
        # Pixel threshold for removing a point via right-click
        self.remove_threshold = 15
        
        self.running = True
        
        pygame.font.init()
        self.font = pygame.font.SysFont("Courier", 16, bold=True)

    def _distance(self, p1, p2):
        return math.hypot(p1[0] - p2[0], p1[1] - p2[1])

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                
            elif event.type == pygame.MOUSEBUTTONDOWN:
                x, y = event.pos
                
                # Left click: Add point
                if event.button == 1:
                    t0 = time.perf_counter()
                    self.manager.insert_point((x, y))
                    t1 = time.perf_counter()
                    self.last_op_time = (t1 - t0) * 1000
                    
                # Right click: Remove nearest point within threshold
                elif event.button == 3:
                    if self.manager.points:
                        closest_point = None
                        min_dist = float('inf')
                        
                        for p in self.manager.points:
                            dist = self._distance((x, y), p)
                            if dist < min_dist:
                                min_dist = dist
                                closest_point = p
                                
                        if min_dist <= self.remove_threshold and closest_point is not None:
                            t0 = time.perf_counter()
                            self.manager.delete_point(closest_point)
                            t1 = time.perf_counter()
                            self.last_op_time = (t1 - t0) * 1000

    def draw_hud(self):
        # Render the Telemetry text
        total_points_text = self.font.render(f"Total Points : {len(self.manager.points)}", True, self.hud_color)
        hull_verts_text = self.font.render(f"Hull Vertices: {len(self.manager.hull)}", True, self.hud_color)
        
        # Highlight operations over 1ms in red, otherwise keep standard color
        time_color = (255, 50, 50) if self.last_op_time > 1.0 else self.hud_color
        time_text = self.font.render(f"Last Operation: {self.last_op_time:.4f} ms", True, time_color)
        
        # Blit to top-left corner
        self.screen.blit(total_points_text, (15, 15))
        self.screen.blit(hull_verts_text, (15, 35))
        self.screen.blit(time_text, (15, 55))

    def draw(self):
        self.screen.fill(self.bg_color)
        
        # Draw the Convex Hull (Neon Green)
        # Polygon requires at least 3 points. Draw a straight line if exactly 2.
        if len(self.manager.hull) >= 3:
            pygame.draw.polygon(self.screen, self.hull_color, self.manager.hull, 2)
        elif len(self.manager.hull) == 2:
            pygame.draw.line(self.screen, self.hull_color, self.manager.hull[0], self.manager.hull[1], 2)
            
        # Draw all active points
        for p in self.manager.points:
            pygame.draw.circle(self.screen, self.point_color, p, self.point_radius)
            
        # Draw Telemetry HUD
        self.draw_hud()
            
        pygame.display.flip()

    def run(self):
        while self.running:
            self.handle_events()
            self.draw()
            # Cap the framerate at 60 FPS
            self.clock.tick(60)
            
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    canvas = Canvas()
    canvas.run()

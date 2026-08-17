import pygame
import sys
from collections import deque

class PaintApp:
    def __init__(self):
        pygame.init()
        
        # Константы
        self.WINDOW_WIDTH = 800
        self.WINDOW_HEIGHT = 800
        self.UI_HEIGHT = 100
        self.BG_COLOR = (255, 255, 255)
        self.CANVAS_SIZE = (self.WINDOW_WIDTH, self.WINDOW_HEIGHT - self.UI_HEIGHT)
        
        # Основные поверхности
        self.screen = pygame.display.set_mode((self.WINDOW_WIDTH, self.WINDOW_HEIGHT))
        self.canvas = pygame.Surface(self.CANVAS_SIZE, pygame.SRCALPHA)
        
        # Настройки окна
        pygame.display.set_caption("Paint 1.0.5")
        try:
            pygame.display.set_icon(pygame.image.load("paint.png"))
        except:
            pass
        
        # Состояние приложения
        self.drawing = False
        self.last_mouse = (0, 0)
        self.current_color = (0, 0, 0, 255)
        self.mode = "pencil"
        self.pen_size = 5
        
        # Палитра цветов
        self.colors = [
            (0, 0, 0), (255, 255, 255), (255, 0, 0), (0, 255, 0),
            (0, 0, 255), (255, 255, 0), (255, 0, 255), (0, 255, 255),
            (128, 128, 128), (255, 128, 0), (128, 0, 255), (0, 128, 128)
        ]
        
        self.color_rects = []
        self.create_color_rects()
    
    def create_color_rects(self):
        """Создаёт прямоугольники для цветов в UI"""
        self.color_rects = []
        color_size = 30
        spacing = 5
        start_x = 20
        ui_y = self.WINDOW_HEIGHT - self.UI_HEIGHT
        y_pos = ui_y + 15
        
        for i, color in enumerate(self.colors):
            x = start_x + i * (color_size + spacing)
            rect = pygame.Rect(x, y_pos, color_size, color_size)
            self.color_rects.append((rect, color))
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    mouse_pos = pygame.mouse.get_pos()
                    
                    # Проверяем, не кликнули ли по UI
                    if mouse_pos[1] >= self.WINDOW_HEIGHT - self.UI_HEIGHT:
                        self.handle_ui_click(mouse_pos)
                    else:
                        # Клик на холсте
                        adjusted_pos = self.adjust_coordinates(mouse_pos)
                        
                        if self.mode == "fill":
                            print(f"Заливка в точке: {adjusted_pos}")
                            self.flood_fill_simple(adjusted_pos[0], adjusted_pos[1])
                        else:
                            self.drawing = True
                            self.last_mouse = adjusted_pos
            
            if event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    self.drawing = False
            
            if event.type == pygame.MOUSEMOTION:
                if self.drawing:
                    mouse_pos = pygame.mouse.get_pos()
                    if mouse_pos[1] < self.WINDOW_HEIGHT - self.UI_HEIGHT:
                        adjusted_pos = self.adjust_coordinates(mouse_pos)
                        self.draw_on_canvas(self.last_mouse, adjusted_pos)
                        self.last_mouse = adjusted_pos
                    else:
                        self.drawing = False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_F1:
                    self.mode = "pencil"
                    print("Режим: Карандаш")
                elif event.key == pygame.K_F2:
                    self.mode = "eraser"
                    print("Режим: Ластик")
                elif event.key == pygame.K_F3:
                    self.mode = "fill"
                    print("Режим: Заливка")
                elif event.key == pygame.K_r:
                    self.canvas.fill((0, 0, 0, 0))
                    print("Холст очищен")
                elif event.key == pygame.K_s:
                    self.save_image()
            
            if event.type == pygame.MOUSEWHEEL:
                if event.y > 0:
                    self.pen_size = min(30, self.pen_size + 1)
                else:
                    self.pen_size = max(1, self.pen_size - 1)
                print(f"Размер кисти: {self.pen_size}")
    
    def handle_ui_click(self, mouse_pos):
        """Обрабатывает клики по UI"""
        for rect, color in self.color_rects:
            if rect.collidepoint(mouse_pos):
                self.current_color = (color[0], color[1], color[2], 255)
                print(f"Выбран цвет: {color}")
                break
    
    def draw_on_canvas(self, start_pos, end_pos):
        """Рисует линию на холсте"""
        if self.mode == "pencil":
            pygame.draw.line(
                self.canvas, 
                self.current_color, 
                start_pos, 
                end_pos, 
                self.pen_size
            )
            pygame.draw.circle(
                self.canvas, 
                self.current_color, 
                end_pos, 
                self.pen_size // 2
            )
        elif self.mode == "eraser":
            pygame.draw.line(
                self.canvas, 
                (0, 0, 0, 0),
                start_pos, 
                end_pos, 
                self.pen_size * 2
            )
            pygame.draw.circle(
                self.canvas, 
                (0, 0, 0, 0), 
                end_pos, 
                self.pen_size
            )
    
    def flood_fill_simple(self, x, y):
        """Простая заливка BFS (работает гарантированно)"""
        import time
        
        width, height = self.CANVAS_SIZE
        if x < 0 or x >= width or y < 0 or y >= height:
            print(f"Точка вне границ: ({x}, {y})")
            return
        
        target_color = self.canvas.get_at((x, y))
        print(f"Целевой цвет: {target_color}")
        print(f"Текущий цвет: {self.current_color}")
        
        if target_color == self.current_color:
            print("Цвета совпадают, заливка не нужна")
            return
        
        canvas = self.canvas
        current_color = self.current_color
        get_at = canvas.get_at
        set_at = canvas.set_at
        
        queue = deque()
        queue.append((x, y))
        visited = set()
        visited.add((x, y))
        
        pixels_changed = 0
        start_time = time.time()
        
        while queue:
            cx, cy = queue.popleft()
            set_at((cx, cy), current_color)
            pixels_changed += 1
            
            # Проверяем 4 соседей
            for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nx, ny = cx + dx, cy + dy
                if 0 <= nx < width and 0 <= ny < height:
                    if (nx, ny) not in visited:
                        if get_at((nx, ny)) == target_color:
                            visited.add((nx, ny))
                            queue.append((nx, ny))
        
        elapsed = time.time() - start_time
        print(f"Залито {pixels_changed} пикселей за {elapsed:.3f} сек")
    
    def save_image(self):
        """Сохраняет рисунок в PNG"""
        try:
            pygame.image.save(self.canvas, "drawing.png")
            print("Рисунок сохранён как drawing.png")
        except Exception as e:
            print(f"Ошибка сохранения: {e}")
    
    def draw_background(self):
        """Рисует фон"""
        pygame.draw.rect(self.screen, self.BG_COLOR, (0, 0, self.WINDOW_WIDTH, self.WINDOW_HEIGHT - self.UI_HEIGHT))
    
    def draw_ui(self):
        """Отрисовка панели инструментов"""
        ui_y = self.WINDOW_HEIGHT - self.UI_HEIGHT
        
        pygame.draw.rect(self.screen, (220, 220, 220), (0, ui_y, self.WINDOW_WIDTH, self.UI_HEIGHT))
        pygame.draw.line(self.screen, (100, 100, 100), (0, ui_y), (self.WINDOW_WIDTH, ui_y), 2)
        
        color_size = 30
        spacing = 5
        start_x = 20
        y_pos = ui_y + 15
        
        for rect, color in self.color_rects:
            pygame.draw.rect(self.screen, color, rect)
            pygame.draw.rect(self.screen, (80, 80, 80), rect, 1)
            if color == self.current_color[:3]:
                pygame.draw.rect(self.screen, (255, 0, 0), rect.inflate(4, 4), 2)
        
        # Текст режимов кисти
        font = pygame.font.Font(None, 24)
        mode_text = f"Режим: {self.mode.upper()}"
        text_surface_mode = font.render(mode_text, True, (0, 0, 0))
        self.screen.blit(text_surface_mode, (self.WINDOW_WIDTH - 150, ui_y + 20))
        
        # Текст размера кисти
        size_text = f"Размер кисти: {self.pen_size}"
        text_surface_size = font.render(size_text, True, (0, 0, 0))
        self.screen.blit(text_surface_size, (self.WINDOW_WIDTH - 300, ui_y + 20))
        
        # Текст подсказок
        help_text = "F1-карандаш F2-ластик F3-заливка R-очистить S-сохранить"
        help_surface = font.render(help_text, True, (80, 80, 80))
        self.screen.blit(help_surface, (20, ui_y + 60))
        
        # Текст цвета
        color_preview_rect = pygame.Rect(self.WINDOW_WIDTH - 60, ui_y + 50, 30, 30)
        pygame.draw.rect(self.screen, self.current_color[:3], color_preview_rect)
        pygame.draw.rect(self.screen, (80, 80, 80), color_preview_rect, 1)
        color_label = font.render("Цвет:", True, (0, 0, 0))
        self.screen.blit(color_label, (self.WINDOW_WIDTH - 110, ui_y + 58))
    
    def draw(self):
        """Отрисовка всего"""
        self.draw_background()
        self.screen.blit(self.canvas, (0, 0))
        self.draw_ui()
        pygame.display.flip()
    
    def adjust_coordinates(self, pos):
        """Переводит координаты мыши в координаты холста"""
        x, y = pos
        # Проверяем, что клик в области холста
        if y >= self.WINDOW_HEIGHT - self.UI_HEIGHT:
            return (x, self.WINDOW_HEIGHT - self.UI_HEIGHT - 1)
        return (x, y)
    
    def run(self):
        """Главный цикл приложения"""
        clock = pygame.time.Clock()
        while True:
            self.handle_events()
            self.draw()
            clock.tick(60)

if __name__ == "__main__":
    app = PaintApp()
    app.run()
import matplotlib.pyplot as plt
import random
import numpy as np # Исправлено: import numpy as np

class MasterMaze:
    def __init__(self, width, height):
        """
        Инициализация лабиринта.
        width, height - внешние размеры в метрах (целые числа).
        """
        self.width = int(width)
        self.height = int(height)
        
        # Хранилище проходов (отсутствующих стенок). 
        self.grid = {}
        for x in range(self.width):
            for y in range(self.height):
                self.grid[(x, y)] = {'right': False, 'top': False}
        
        # Параметры входа
        self.entrance_side = None
        self.entrance_pos = None

    def generate_maze(self):
        """Генерация лабиринта алгоритмом Recursive Backtracker."""
        stack = [(0, 0)]
        visited = {(0, 0)}
        
        while stack:
            current_x, current_y = stack[-1]
            neighbors = []
            
            if current_x + 1 < self.width and (current_x + 1, current_y) not in visited:
                neighbors.append(((current_x + 1, current_y), 'right'))
            if current_y + 1 < self.height and (current_x, current_y + 1) not in visited:
                neighbors.append(((current_x, current_y + 1), 'top'))
            if current_x - 1 >= 0 and (current_x - 1, current_y) not in visited:
                neighbors.append(((current_x - 1, current_y), 'left'))
            if current_y - 1 >= 0 and (current_x, current_y - 1) not in visited:
                neighbors.append(((current_x, current_y - 1), 'bottom'))
            
            if neighbors:
                next_cell, direction = random.choice(neighbors)
                nx, ny = next_cell
                
                if direction == 'right':
                    self.grid[(current_x, current_y)]['right'] = True
                elif direction == 'top':
                    self.grid[(current_x, current_y)]['top'] = True
                elif direction == 'left':
                    self.grid[(nx, ny)]['right'] = True
                elif direction == 'bottom':
                    self.grid[(nx, ny)]['top'] = True
                
                visited.add(next_cell)
                stack.append(next_cell)
            else:
                stack.pop()

    def create_entrance(self):
        """Создание входа в лабиринт."""
        sides = ['bottom', 'top', 'left', 'right']
        self.entrance_side = random.choice(sides)
        
        if self.entrance_side in ['bottom', 'top']:
            min_pos = max(1, self.width // 4)
            max_pos = min(self.width - 2, 3 * self.width // 4)
            self.entrance_pos = random.randint(min_pos, max_pos)
        else:
            min_pos = max(1, self.height // 4)
            max_pos = min(self.height - 2, 3 * self.height // 4)
            self.entrance_pos = random.randint(min_pos, max_pos)
        
        print(f"✓ Вход создан: сторона '{self.entrance_side}', позиция {self.entrance_pos}")

    def enforce_constraints(self):
        """Проверка ограничения на максимальную длину стенки."""
        max_len_h = self.width - 1
        max_len_v = self.height - 1
        
        # Горизонтальные проверки
        for y in range(self.height - 1):
            current_len = 0
            start_x = 0
            for x in range(self.width):
                if not self.grid[(x, y)]['top']:
                    current_len += 1
                else:
                    if current_len > max_len_h:
                        break_idx = random.randint(start_x, x - 1)
                        self.grid[(break_idx, y)]['top'] = True
                    current_len = 0
                    start_x = x + 1
            if current_len > max_len_h:
                break_idx = random.randint(start_x, self.width - 1)
                self.grid[(break_idx, y)]['top'] = True

        # Вертикальные проверки
        for x in range(self.width - 1):
            current_len = 0
            start_y = 0
            for y in range(self.height):
                if not self.grid[(x, y)]['right']:
                    current_len += 1
                else:
                    if current_len > max_len_v:
                        break_idx = random.randint(start_y, y - 1)
                        self.grid[(x, break_idx)]['right'] = True
                    current_len = 0
                    start_y = y + 1
            if current_len > max_len_v:
                break_idx = random.randint(start_y, self.height - 1)
                self.grid[(x, break_idx)]['right'] = True

    def draw_and_save_pdf(self, filename="maze_map.pdf"):
        """
        Отрисовка лабиринта под формат А5 (альбомная ориентация) и сохранение в PDF.
        """
        # Размеры А5 в дюймах: 148x210 мм -> ~5.83 x 8.27 дюйма
        # Используем альбомную ориентацию (ширина больше высоты), чтобы лабиринт влезал лучше
        a5_width_inches = 8.27
        a5_height_inches = 5.83
        
        # Создаем фигуру заданного размера
        fig = plt.figure(figsize=(a5_width_inches, a5_height_inches))
        ax = fig.add_subplot(111)
        
        # Настройка осей
        ax.set_xlim(0, self.width)
        ax.set_ylim(0, self.height)
        ax.set_aspect('equal') # Сохраняем пропорции 1:1 для ячеек
        ax.axis('off') # Убираем оси
        
        line_width = 1.5 # Чуть тоньше линии для печати на А5, чтобы не сливались
        
        # Рисуем внешнюю границу с разрывом для входа
        if self.entrance_side == 'bottom':
            ax.plot([0, self.entrance_pos], [0, 0], color='black', linewidth=line_width)
            ax.plot([self.entrance_pos + 1, self.width], [0, 0], color='black', linewidth=line_width)
            ax.plot([self.width, self.width], [0, self.height], color='black', linewidth=line_width)
            ax.plot([self.width, 0], [self.height, self.height], color='black', linewidth=line_width)
            ax.plot([0, 0], [self.height, 0], color='black', linewidth=line_width)
            
        elif self.entrance_side == 'top':
            ax.plot([0, self.entrance_pos], [self.height, self.height], color='black', linewidth=line_width)
            ax.plot([self.entrance_pos + 1, self.width], [self.height, self.height], color='black', linewidth=line_width)
            ax.plot([self.width, self.width], [self.height, 0], color='black', linewidth=line_width)
            ax.plot([self.width, 0], [0, 0], color='black', linewidth=line_width)
            ax.plot([0, 0], [0, self.height], color='black', linewidth=line_width)
            
        elif self.entrance_side == 'left':
            ax.plot([0, 0], [0, self.entrance_pos], color='black', linewidth=line_width)
            ax.plot([0, 0], [self.entrance_pos + 1, self.height], color='black', linewidth=line_width)
            ax.plot([0, self.width], [self.height, self.height], color='black', linewidth=line_width)
            ax.plot([self.width, self.width], [self.height, 0], color='black', linewidth=line_width)
            ax.plot([self.width, 0], [0, 0], color='black', linewidth=line_width)
            
        elif self.entrance_side == 'right':
            ax.plot([self.width, self.width], [0, self.entrance_pos], color='black', linewidth=line_width)
            ax.plot([self.width, self.width], [self.entrance_pos + 1, self.height], color='black', linewidth=line_width)
            ax.plot([self.width, 0], [self.height, self.height], color='black', linewidth=line_width)
            ax.plot([0, 0], [self.height, 0], color='black', linewidth=line_width)
            ax.plot([0, 0], [0, self.height], color='black', linewidth=line_width)
        
        # Рисуем внутренние стенки
        for x in range(self.width):
            for y in range(self.height):
                if not self.grid[(x, y)]['right'] and x < self.width - 1:
                    ax.plot([x + 1, x + 1], [y, y + 1], color='black', linewidth=line_width)
                if not self.grid[(x, y)]['top'] and y < self.height - 1:
                    ax.plot([x, x + 1], [y + 1, y + 1], color='black', linewidth=line_width)
                    
        # Сохраняем с обрезкой лишних полей
        plt.tight_layout(pad=0.1) # Минимальные отступы
        plt.savefig(filename, format='pdf', bbox_inches='tight')
        plt.close()
        print(f"\n✅ Карта сохранена в файл: {filename} (формат А5)")


# =====================================================
# ГЛАВНАЯ ПРОГРАММА
# =====================================================
if __name__ == "__main__":
    print("=" * 60)
    print("       🌀 МАСТЕР ЛАБИРИНТ - Генератор карт А5 🌀")
    print("=" * 60)
    print("\nПрограмма генерирует лабиринт для печати на листе А5.")
    print("-" * 60)
    
    # Запрос ширины
    while True:
        try:
            w_input = input("\n📏 Введите ШИРИНУ лабиринта (метров, 5-50): ")
            w = int(w_input)
            if 5 <= w <= 50:
                break
            else:
                print("❌ Ошибка: размер должен быть от 5 до 50 метров")
        except ValueError:
            print("❌ Ошибка: введите целое число")
        except KeyboardInterrupt:
            exit(0)
    
    # Запрос высоты
    while True:
        try:
            h_input = input("📏 Введите ВЫСОТУ лабиринта (метров, 5-50): ")
            h = int(h_input)
            if 5 <= h <= 50:
                break
            else:
                print("❌ Ошибка: размер должен быть от 5 до 50 метров")
        except ValueError:
            print("❌ Ошибка: введите целое число")
        except KeyboardInterrupt:
            exit(0)
    
    print("\n" + "=" * 60)
    print(f"🔄 Генерация лабиринта {w}x{h} метров...")
    print("=" * 60)
    
    try:
        maze = MasterMaze(w, h)
        print("✓ Создание структуры...")
        maze.generate_maze()
        print("✓ Создание входа...")
        maze.create_entrance()
        print("✓ Проверка ограничений...")
        maze.enforce_constraints()
        print("✓ Отрисовка А5 PDF...")
        
        filename = f"MasterMaze_A5_{w}x{h}.pdf"
        maze.draw_and_save_pdf(filename)
        
        print("\n" + "=" * 60)
        print("🎉 ГОТОВО!")
        print("=" * 60)
        print(f"\n📁 Файл: {filename}")
        print(f"📐 Размер лабиринта: {w} x {h} метров")
        print(f"🖨️  Формат печати: А5 (альбомная ориентация)")
        print("\nОткройте PDF и распечатайте на листе А5.")
        print("=" * 60 + "\n")
        
    except Exception as e:
        print(f"\n❌ Произошла ошибка: {e}")
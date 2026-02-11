import pygame  # Импортируем библиотеку pygame для работы с графикой и окнами
import sys  # Импортируем библиотеку sys для работы с системными функциями
import os
import math
# Initialize pygame
pygame.init()  # Инициализируем все модули pygame

# Set up the display
screen = pygame.display.set_mode((800, 600))  # Создаем окно размером 800x600 пикселей
pygame.display.set_caption("Window with a Dot")  # Устанавливаем заголовок окна
#Функция отрисовки квадрата разного размера и цвета

# def draw_triangle(x, y, colr):
#     pygame.draw.line(screen, colr, (x, y), (x+6, y-8), 1)  # Рисуем черную линию от верхнего левого угла до нижнего правого угла
#     pygame.draw.line(screen, colr, (x+6, y-8), (x+12, y+8), 1)  # Рисуем черную линию от верхнего левого угла до нижнего правого угла
#     pygame.draw.line(screen, colr, (x+12, y+8), (x, y), 1)  # Рисуем черную линию от верхнего левого угла до нижнего правого угла
def draw_square(d, colr):
    pygame.draw.line(screen, colr, (0, 0), (0, d), 1)  # Рисуем черную линию от верхнего левого угла до нижнего правого угла
    pygame.draw.line(screen, colr, (0, d), (d, d), 1)  # Рисуем черную линию от верхнего левого угла до нижнего правого угла
    pygame.draw.line(screen, colr, (d, d), (d, 0), 1)  # Рисуем черную линию от верхнего левого угла до нижнего правого угла
    pygame.draw.line(screen, colr, (d, 0), (0, 0), 1)  # Рисуем черную линию от верхнего левого угла до нижнего правого угла






def draw_square_xy(x, y, d, colr):
    # x, y - координаты верхнего левого угла
    # d - длина стороны квадрата
    pygame.draw.line(screen, colr, (x, y), (x+d, y), 1)  # Верхняя линия (слева направо)
    pygame.draw.line(screen, colr, (x+d, y), (x+d, y+d), 1)  # Правая линия (сверху вниз)
    pygame.draw.line(screen, colr, (x+d, y+d), (x, y+d), 1)  # Нижняя линия (справа налево)
    pygame.draw.line(screen, colr, (x, y+d), (x, y), 1)  # Левая линия (снизу вверх)

# def draw_square_xy(x, y, d, colr):
#     pygame.draw.line(screen, colr, (x, y), (x, d), 1)  # Рисуем черную линию от верхнего левого угла до нижнего правого угла
#     pygame.draw.line(screen, colr, (x, d), (d, d), 1)  # Рисуем черную линию от верхнего левого угла до нижнего правого угла
#     pygame.draw.line(screen, colr, (d, d), (d, y), 1)  # Рисуем черную линию от верхнего левого угла до нижнего правого угла
#     pygame.draw.line(screen, colr, (d, y), (x, y), 1)  # Рисуем черную линию от верхнего левого угла до нижнего правого угла


def draw_square_from_centre(x, y, d, colr):
    draw_square_xy(x-d//2, y-d//2, d, colr)





# Define colors
WHITE = (255, 255, 255)  # Определяем белый цвет в формате RGB
BLACK = (0, 0, 0)  # Определяем черный цвет в формате RGB
RED = (255, 0, 0)  # Определяем красный цвет в формате RGB

# Main loop
running = True  # Переменная для работы основного цикла программы

#screen.fill(WHITE)  # Заполняем окно белым цветом
#pygame.display.flip()  # Обновляем содержимое окна
#draw_square(100, (0, 0, 255))  # Рисуем квадрат размером 100 пикселей синего цвета

# for size in range(1, 200, 1):  # Увеличиваем размер квадрата от 1 до 200 с шагом 1
#     draw_square_from_centre(200, 200, size, RED)  # Рисуем квадрат поверх предыдущего
#     pygame.display.flip()  # Обновляем экран
#     pygame.time.delay(50)  # Задержка 50 миллисекунд
big_size = 100  # Размер большого квадрата
half = big_size // 2  # Половина = 10

# for size in range(1, half + 1, 1):  # От 1 до half включительно
#     # Левый верхний — растёт вправо-вниз
#     draw_square_xy(0, 0, size, RED)
    
#     # Правый верхний — растёт влево-вниз
#     draw_square_xy(big_size - size, 0, size, RED)
    
#     # Левый нижний — растёт вправо-вверх
#     draw_square_xy(0, big_size - size, size, RED)
    
#     # Правый нижний — растёт влево-вверх
#     draw_square_xy(big_size - size, big_size - size, size, RED)
    
#     pygame.display.flip()
#     pygame.time.delay(50)
# draw_triangle(50, 50, RED)
# def trianglex(x, y, dx, dy, colr):
#   for n in range(1, 4, 1):
#     if n==3:
#        pygame.draw.line(screen, colr, (x+dx*(n-1), y+dy), (x, y), 1)
#     if n==1:
#         pygame.draw.line(screen, colr, (x, y), (x+dx*n, y-dy), 1)
#     if n==2:
#         pygame.draw.line(screen, colr, (x+dx*(n-1), y-dy), (x+dx*n, y+dy), 1)
#     pygame.display.flip() 

# trianglex(50, 50, 6, 8, RED)    
def draw_isosceles_triangle(x, y, dx, dy, colr):
    vertices = [
        (x, y),              # [0] вершина сверху
        (x - dx, y + dy),    # [1] левая вершина
        (x + dx, y + dy)     # [2] правая вершина
    ]
    
    for i in range(3):
        start = vertices[i]
        end = vertices[(i + 1) % 3]
        pygame.draw.line(screen, colr, start, end, 1)

def draw_rotating_triangle(x, y, size, angle, colr):
    """Треугольник, который РЕАЛЬНО вращается"""
    # Начальные вершины (направление вправо, угол 0°)
    # Вершина справа
    v1_x, v1_y = size, 0
    # Левая верхняя вершина
    v2_x, v2_y = -size//2, -size
    # Левая нижняя вершина
    v3_x, v3_y = -size//2, size
    
    # Применяем вращение ко всем вершинам
    cos_a = math.cos(angle)
    sin_a = math.sin(angle)
    
    vertices = []
    for vx, vy in [(v1_x, v1_y), (v2_x, v2_y), (v3_x, v3_y)]:
        # Формула вращения точки
        new_x = int(vx * cos_a - vy * sin_a)
        new_y = int(vx * sin_a + vy * cos_a)
        vertices.append((x + new_x, y + new_y))
    
    # Рисуем треугольник
    for i in range(3):
        start = vertices[i]
        end = vertices[(i + 1) % 3]
        pygame.draw.line(screen, colr, start, end, 1)

# # #draw_isosceles_triangle(100, 50, 30, 40, RED)
# # pygame.display.flip()

color=[(255, 0, 0), (255, 127, 0), (255, 255, 0), (127, 255, 0), (0, 255, 0), (0, 255, 127), (0, 255, 255), (0, 127, 255), (0, 0, 255), (127, 0, 255)]
# for t in range(1, 100, 1):
#     screen.fill(WHITE)  # Очищаем экран
#     k=t%10
#     draw_isosceles_triangle(100+t, 50+t, 30*t//100, 40*t//100, color[k])
#     pygame.display.flip()
#     pygame.time.delay(5) 

for t in range(0, 360, 5):  # От 0 до 360 градусов
    screen.fill(WHITE)
    
    angle = math.radians(t)  # Переводим градусы в радианы
    
    k = t // 36 % 10  # Меняем цвет каждые 36 градусов
    
    # Используем новую функцию для НАСТОЯЩЕГО вращения
    draw_rotating_triangle(200, 200, 40, angle, color[k])
    
    pygame.display.flip()
    pygame.time.delay(30)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False



# def sq():
#     for size in range(150, 9, -1):
#         screen.fill(WHITE)  # Очищаем экран
#         for inner_size in range(size, 0, -1):
#             draw_square_xy(0, 0, inner_size, RED) 
#         if size==10:
#             for inner_size in range(size, 151, 1):
#                 draw_square_xy(0, 0, inner_size, RED) 
#                 pygame.display.flip()  # Обновляем экран
#                 pygame.time.delay(5)  # Задержка 50 миллисекунд
#             if size==150: 
#                 sq()  
#         pygame.display.flip()  # Обновляем экран
#         pygame.time.delay(5)  # Задержка 50 миллисекунд
# sq()
           
# for size in range(200, 0, -1):  # Уменьшаем от 200 до 1
#     screen.fill(WHITE)  # Очищаем экран
    
#     # Рисуем все контуры от size до 0, чтобы создать заливку
#     for inner_size in range(size, 0, -1):
#         draw_square_xy(0, 0, inner_size, RED)
    
#     pygame.display.flip()  # Обновляем экран ОДИН раз
#     pygame.time.delay(50)  # Задержка ОДИН раз

# for size in range(200, 0, -1): 
#     screen.fill(WHITE)
#     # Рисуем квадрат поверх предыдущего 
#     for sizee in range(200, size,-1):
#         draw_square_xy(0, 0, sizee, RED)
#         pygame.display.flip()  # Обновляем экран
  
#     pygame.display.flip()  # Обновляем экран
#     pygame.time.delay(50)  # Задержка 50 миллисекунд

# for size in range(200, 0, -1): 
#     # screen.fill(WHITE)
#     draw_square_xy(0, 0, size, WHITE)  # Рисуем квадрат поверх предыдущего 
#     pygame.display.flip()  # Обновляем экран
#     pygame.time.delay(50)  # Задержка 50 миллисекунд

# draw_square_xy(0,0, n, (0, 255, 0))  # Рисуем квадрат размером 50 пикселей красного цвета


# draw_filled_square_from_centre(25,25, n, (0, 0, 0)) 





pygame.display.flip()  # Обновляем содержимое окна

while running:  # Основной цикл программы
    for event in pygame.event.get():  # Обрабатываем все события, которые происходят в окне
        if event.type == pygame.QUIT:  # Если событие - закрытие окна
            running = False  # Завершаем цикл


pygame.quit()  # Завершаем работу pygame





######################
##++++++++++++++++++##
##+     .......    +##
##       ####      +##
##       #  #       ##
##       ####       ##
##                  ##
##                  ##
######################







#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Генератор цветовых палитр
Создает красивые цветовые схемы для дизайна
"""

import random
import colorsys

def hex_to_rgb(hex_color):
    """Конвертирует HEX в RGB"""
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

def rgb_to_hex(rgb):
    """Конвертирует RGB в HEX"""
    return '#' + ''.join([f'{int(c):02x}' for c in rgb])

def rgb_to_hsl(rgb):
    """Конвертирует RGB в HSL"""
    r, g, b = [x/255.0 for x in rgb]
    return colorsys.rgb_to_hls(r, g, b)

def hsl_to_rgb(hsl):
    """Конвертирует HSL в RGB"""
    h, l, s = hsl
    r, g, b = colorsys.hls_to_rgb(h, l, s)
    return tuple(int(x * 255) for x in (r, g, b))

def generate_complementary(base_color):
    """Генерирует комплементарную палитру"""
    rgb = hex_to_rgb(base_color)
    h, l, s = rgb_to_hsl(rgb)
    
    # Комплементарный цвет (противоположный на цветовом круге)
    comp_h = (h + 0.5) % 1.0
    comp_rgb = hsl_to_rgb((comp_h, l, s))
    
    return [base_color, rgb_to_hex(comp_rgb)]

def generate_triadic(base_color):
    """Генерирует триадную палитру"""
    rgb = hex_to_rgb(base_color)
    h, l, s = rgb_to_hsl(rgb)
    
    colors = [base_color]
    for i in [1, 2]:
        new_h = (h + (i * 1/3)) % 1.0
        new_rgb = hsl_to_rgb((new_h, l, s))
        colors.append(rgb_to_hex(new_rgb))
    
    return colors

def generate_analogous(base_color, count=5):
    """Генерирует аналогичную палитру"""
    rgb = hex_to_rgb(base_color)
    h, l, s = rgb_to_hsl(rgb)
    
    colors = []
    step = 0.05  # 18 градусов
    
    for i in range(count):
        new_h = (h + (i - count//2) * step) % 1.0
        new_rgb = hsl_to_rgb((new_h, l, s))
        colors.append(rgb_to_hex(new_rgb))
    
    return colors

def generate_monochromatic(base_color, count=5):
    """Генерирует монохроматическую палитру"""
    rgb = hex_to_rgb(base_color)
    h, l, s = rgb_to_hsl(rgb)
    
    colors = []
    for i in range(count):
        # Изменяем яркость
        new_l = max(0.1, min(0.9, l + (i - count//2) * 0.15))
        new_rgb = hsl_to_rgb((h, new_l, s))
        colors.append(rgb_to_hex(new_rgb))
    
    return colors

def generate_random_palette(count=5):
    """Генерирует случайную палитру"""
    colors = []
    for _ in range(count):
        # Случайные значения HSL для гармоничных цветов
        h = random.random()
        s = random.uniform(0.4, 0.9)
        l = random.uniform(0.3, 0.8)
        
        rgb = hsl_to_rgb((h, l, s))
        colors.append(rgb_to_hex(rgb))
    
    return colors

def display_palette(colors, title="Палитра"):
    """Отображает палитру в консоли"""
    print(f"\n🎨 {title}")
    print("=" * 40)
    
    for i, color in enumerate(colors, 1):
        rgb = hex_to_rgb(color)
        print(f"{i}. {color.upper()} | RGB{rgb}")
        
        # Простая визуализация цвета в консоли
        print(f"   ████████████")

def get_color_info(hex_color):
    """Получает информацию о цвете"""
    rgb = hex_to_rgb(hex_color)
    h, l, s = rgb_to_hsl(rgb)
    
    # Определяем название цвета приблизительно
    color_names = {
        (0.0, 0.1): "красный", (0.1, 0.2): "оранжевый",
        (0.2, 0.35): "желтый", (0.35, 0.5): "зеленый",
        (0.5, 0.65): "голубой", (0.65, 0.8): "синий",
        (0.8, 1.0): "фиолетовый"
    }
    
    color_name = "неопределенный"
    for (min_h, max_h), name in color_names.items():
        if min_h <= h < max_h:
            color_name = name
            break
    
    brightness = "темный" if l < 0.4 else "светлый" if l > 0.7 else "средний"
    saturation = "бледный" if s < 0.3 else "насыщенный" if s > 0.7 else "умеренный"
    
    return {
        'hex': hex_color.upper(),
        'rgb': rgb,
        'hsl': (round(h*360), round(l*100), round(s*100)),
        'name': f"{brightness} {saturation} {color_name}"
    }

def save_palette(colors, filename):
    """Сохраняет палитру в файл"""
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("🎨 Цветовая палитра\n")
        f.write("=" * 30 + "\n\n")
        
        for i, color in enumerate(colors, 1):
            info = get_color_info(color)
            f.write(f"{i}. {info['hex']}\n")
            f.write(f"   RGB: {info['rgb']}\n")
            f.write(f"   HSL: {info['hsl']}\n")
            f.write(f"   Описание: {info['name']}\n\n")
    
    print(f"✅ Палитра сохранена в {filename}")

def main():
    print("=== ГЕНЕРАТОР ЦВЕТОВЫХ ПАЛИТР ===\n")
    
    while True:
        print("1. Комплементарная палитра")
        print("2. Триадная палитра")
        print("3. Аналогичная палитра")
        print("4. Монохроматическая палитра")
        print("5. Случайная палитра")
        print("6. Информация о цвете")
        print("7. Выход")
        
        choice = input("\nВыберите тип палитры: ")
        
        if choice in ["1", "2", "3", "4"]:
            base_color = input("Введите базовый цвет (HEX, например #FF5733): ")
            
            if not base_color.startswith('#'):
                base_color = '#' + base_color
            
            try:
                # Проверяем корректность HEX
                hex_to_rgb(base_color)
                
                if choice == "1":
                    colors = generate_complementary(base_color)
                    display_palette(colors, "Комплементарная палитра")
                elif choice == "2":
                    colors = generate_triadic(base_color)
                    display_palette(colors, "Триадная палитра")
                elif choice == "3":
                    colors = generate_analogous(base_color)
                    display_palette(colors, "Аналогичная палитра")
                elif choice == "4":
                    colors = generate_monochromatic(base_color)
                    display_palette(colors, "Монохроматическая палитра")
                
                # Предложение сохранить
                save = input("\nСохранить палитру в файл? (y/n): ")
                if save.lower() == 'y':
                    filename = input("Имя файла: ") or "palette.txt"
                    save_palette(colors, filename)
                    
            except ValueError:
                print("❌ Некорректный HEX цвет")
                
        elif choice == "5":
            try:
                count = int(input("Количество цветов (по умолчанию 5): ") or "5")
                colors = generate_random_palette(count)
                display_palette(colors, "Случайная палитра")
                
                save = input("\nСохранить палитру в файл? (y/n): ")
                if save.lower() == 'y':
                    filename = input("Имя файла: ") or "random_palette.txt"
                    save_palette(colors, filename)
                    
            except ValueError:
                print("❌ Введите корректное число")
                
        elif choice == "6":
            color = input("Введите цвет (HEX): ")
            if not color.startswith('#'):
                color = '#' + color
            
            try:
                info = get_color_info(color)
                print(f"\n🔍 ИНФОРМАЦИЯ О ЦВЕТЕ")
                print("=" * 30)
                print(f"HEX: {info['hex']}")
                print(f"RGB: {info['rgb']}")
                print(f"HSL: {info['hsl']}° {info['hsl'][1]}% {info['hsl'][2]}%")
                print(f"Описание: {info['name']}")
                
            except ValueError:
                print("❌ Некорректный HEX цвет")
                
        elif choice == "7":
            break
            
        print("\n" + "="*40 + "\n")

if __name__ == "__main__":
    main()

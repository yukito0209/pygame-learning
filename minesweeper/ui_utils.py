"""
UI 绘图辅助函数
提供现代化液态玻璃风格的绘图功能
"""

import pygame
import math


def draw_rounded_rect(surface, color, rect, radius, border_width=0, border_color=None):
    """
    绘制圆角矩形
    
    Args:
        surface: pygame Surface 对象
        color: 填充颜色 (R, G, B) 或 (R, G, B, A)
        rect: 矩形区域 (x, y, width, height)
        radius: 圆角半径
        border_width: 边框宽度（0表示无边框）
        border_color: 边框颜色
    """
    x, y, width, height = rect
    radius = min(radius, width // 2, height // 2)
    
    # 如果颜色包含 alpha 通道，创建临时 surface
    if len(color) == 4:
        temp_surface = pygame.Surface((width, height), pygame.SRCALPHA)
        temp_surface.fill((0, 0, 0, 0))
        
        # 绘制圆角矩形到临时 surface
        pygame.draw.rect(temp_surface, color, (0, 0, width, height), border_radius=radius)
        
        # 如果有边框
        if border_width > 0 and border_color:
            pygame.draw.rect(temp_surface, border_color, (0, 0, width, height), 
                           width=border_width, border_radius=radius)
        
        # 将临时 surface 绘制到目标 surface
        surface.blit(temp_surface, (x, y))
    else:
        # 不透明颜色，直接绘制
        pygame.draw.rect(surface, color, rect, border_radius=radius)
        if border_width > 0 and border_color:
            pygame.draw.rect(surface, border_color, rect, width=border_width, border_radius=radius)


def draw_glass_rect(surface, rect, radius=10, opacity=180):
    """
    绘制玻璃态矩形（带模糊效果的半透明矩形）
    
    Args:
        surface: pygame Surface 对象
        rect: 矩形区域 (x, y, width, height)
        radius: 圆角半径
        opacity: 不透明度 (0-255)
    """
    x, y, width, height = rect
    
    # 创建玻璃效果的 surface
    glass_surface = pygame.Surface((width, height), pygame.SRCALPHA)
    
    # 主体：半透明白色
    main_color = (255, 255, 255, opacity)
    pygame.draw.rect(glass_surface, main_color, (0, 0, width, height), border_radius=radius)
    
    # 顶部高光
    highlight_height = height // 3
    highlight_color = (255, 255, 255, min(opacity + 40, 255))
    pygame.draw.rect(glass_surface, highlight_color, 
                    (0, 0, width, highlight_height), border_radius=radius)
    
    # 边框
    border_color = (255, 255, 255, min(opacity + 60, 255))
    pygame.draw.rect(glass_surface, border_color, (0, 0, width, height), 
                    width=2, border_radius=radius)
    
    surface.blit(glass_surface, (x, y))


def draw_shadow(surface, rect, radius=10, offset=(4, 4), blur=10, opacity=50):
    """
    绘制柔和阴影
    
    Args:
        surface: pygame Surface 对象
        rect: 矩形区域 (x, y, width, height)
        radius: 圆角半径
        offset: 阴影偏移 (x_offset, y_offset)
        blur: 模糊程度（简化版，使用多层半透明）
        opacity: 阴影不透明度 (0-255)
    """
    x, y, width, height = rect
    offset_x, offset_y = offset
    
    # 创建阴影 surface
    shadow_surface = pygame.Surface((width + blur * 2, height + blur * 2), pygame.SRCALPHA)
    
    # 绘制多层阴影模拟模糊效果
    layers = 5
    for i in range(layers):
        layer_opacity = opacity * (layers - i) // (layers * 2)
        layer_color = (0, 0, 0, layer_opacity)
        layer_offset = blur * i // layers
        
        pygame.draw.rect(shadow_surface, layer_color,
                        (layer_offset, layer_offset, width + blur - layer_offset * 2, 
                         height + blur - layer_offset * 2),
                        border_radius=radius)
    
    surface.blit(shadow_surface, (x + offset_x - blur, y + offset_y - blur))


def draw_gradient_rect(surface, rect, color_top, color_bottom, radius=0):
    """
    绘制渐变矩形
    
    Args:
        surface: pygame Surface 对象
        rect: 矩形区域 (x, y, width, height)
        color_top: 顶部颜色 (R, G, B)
        color_bottom: 底部颜色 (R, G, B)
        radius: 圆角半径
    """
    x, y, width, height = rect
    
    # 创建渐变 surface
    gradient_surface = pygame.Surface((width, height), pygame.SRCALPHA)
    
    # 逐行绘制渐变
    for i in range(height):
        ratio = i / height
        r = int(color_top[0] * (1 - ratio) + color_bottom[0] * ratio)
        g = int(color_top[1] * (1 - ratio) + color_bottom[1] * ratio)
        b = int(color_top[2] * (1 - ratio) + color_bottom[2] * ratio)
        
        pygame.draw.line(gradient_surface, (r, g, b), (0, i), (width, i))
    
    # 如果需要圆角，创建遮罩
    if radius > 0:
        mask_surface = pygame.Surface((width, height), pygame.SRCALPHA)
        pygame.draw.rect(mask_surface, (255, 255, 255, 255), (0, 0, width, height), 
                        border_radius=radius)
        gradient_surface.blit(mask_surface, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
    
    surface.blit(gradient_surface, (x, y))


def draw_3d_button(surface, rect, color, pressed=False, radius=8):
    """
    绘制 3D 按钮效果
    
    Args:
        surface: pygame Surface 对象
        rect: 矩形区域 (x, y, width, height)
        color: 按钮颜色 (R, G, B) 或 (R, G, B, A)
        pressed: 是否按下状态
        radius: 圆角半径
    """
    x, y, width, height = rect
    
    if pressed:
        # 按下状态：暗一些，阴影向内
        if len(color) == 4:
            darker_color = (max(0, color[0] - 30), max(0, color[1] - 30), 
                          max(0, color[2] - 30), color[3])
        else:
            darker_color = (max(0, color[0] - 30), max(0, color[1] - 30), 
                          max(0, color[2] - 30))
        
        draw_rounded_rect(surface, darker_color, (x + 2, y + 2, width - 2, height - 2), radius)
    else:
        # 正常状态：绘制阴影
        draw_shadow(surface, rect, radius, offset=(3, 3), blur=6, opacity=40)
        draw_rounded_rect(surface, color, rect, radius)
        
        # 顶部高光
        if len(color) == 4:
            highlight_color = (min(255, color[0] + 30), min(255, color[1] + 30), 
                             min(255, color[2] + 30), color[3])
        else:
            highlight_color = (min(255, color[0] + 30), min(255, color[1] + 30), 
                             min(255, color[2] + 30))
        
        highlight_rect = (x, y, width, height // 3)
        draw_rounded_rect(surface, highlight_color, highlight_rect, radius)


def draw_icon_flag(surface, center, size, color):
    """
    绘制旗帜图标
    
    Args:
        surface: pygame Surface 对象
        center: 中心点 (x, y)
        size: 图标大小
        color: 旗帜颜色
    """
    x, y = center
    
    # 旗杆
    pole_color = (100, 100, 100)
    pole_width = max(2, size // 10)
    pygame.draw.line(surface, pole_color, 
                    (x, y - size // 2), (x, y + size // 2), pole_width)
    
    # 旗帜（三角形）
    flag_points = [
        (x, y - size // 2),
        (x + size // 2, y - size // 4),
        (x, y)
    ]
    pygame.draw.polygon(surface, color, flag_points)
    
    # 旗帜阴影
    shadow_color = (max(0, color[0] - 50), max(0, color[1] - 50), max(0, color[2] - 50))
    pygame.draw.polygon(surface, shadow_color, flag_points, 2)


def draw_icon_mine(surface, center, size, color):
    """
    绘制地雷图标
    
    Args:
        surface: pygame Surface 对象
        center: 中心点 (x, y)
        size: 图标大小
        color: 地雷颜色
    """
    x, y = center
    radius = size // 3
    
    # 主体圆形
    pygame.draw.circle(surface, color, (x, y), radius)
    
    # 高光
    highlight_color = (min(255, color[0] + 80), min(255, color[1] + 80), min(255, color[2] + 80))
    pygame.draw.circle(surface, highlight_color, (x - radius // 3, y - radius // 3), radius // 4)
    
    # 尖刺
    spike_length = size // 2
    spike_width = max(2, size // 15)
    
    # 8个方向的尖刺
    for angle in range(0, 360, 45):
        rad = math.radians(angle)
        end_x = x + int(spike_length * math.cos(rad))
        end_y = y + int(spike_length * math.sin(rad))
        pygame.draw.line(surface, color, (x, y), (end_x, end_y), spike_width)


def draw_icon_question(surface, center, size, color):
    """
    绘制问号图标
    
    Args:
        surface: pygame Surface 对象
        center: 中心点 (x, y)
        size: 图标大小
        color: 问号颜色
    """
    # 使用字体绘制问号
    font = pygame.font.Font(None, size)
    text = font.render('?', True, color)
    text_rect = text.get_rect(center=center)
    surface.blit(text, text_rect)


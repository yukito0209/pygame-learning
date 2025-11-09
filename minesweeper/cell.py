"""
单元格类
表示扫雷游戏中的一个格子
"""

import pygame
from .constants import (
    CELL_SIZE, CELL_PADDING, CELL_BORDER_RADIUS,
    CELL_STATE_COVERED, CELL_STATE_UNCOVERED, CELL_STATE_FLAGGED, CELL_STATE_QUESTION,
    CELL_COVERED_BG, CELL_COVERED_BORDER, CELL_UNCOVERED_BG, CELL_UNCOVERED_BORDER,
    NUMBER_COLORS, FLAG_COLOR, MINE_COLOR, MINE_HIGHLIGHT, TEXT_COLOR, EXPLOSION_COLOR
)
from .ui_utils import (draw_rounded_rect, draw_shadow, draw_3d_button,
                       draw_icon_flag, draw_icon_mine, draw_icon_question)


class Cell:
    """单元格类"""
    
    def __init__(self, row, col):
        """
        初始化单元格
        
        Args:
            row: 行号
            col: 列号
        """
        self.row = row
        self.col = col
        self.is_mine = False  # 是否是地雷
        self.adjacent_mines = 0  # 周围地雷数量
        self.state = CELL_STATE_COVERED  # 单元格状态
        
    def reset(self):
        """重置单元格状态"""
        self.is_mine = False
        self.adjacent_mines = 0
        self.state = CELL_STATE_COVERED
        
    def uncover(self):
        """翻开单元格"""
        if self.state == CELL_STATE_COVERED or self.state == CELL_STATE_QUESTION:
            self.state = CELL_STATE_UNCOVERED
            return True
        return False
        
    def toggle_flag(self):
        """切换旗帜标记"""
        if self.state == CELL_STATE_COVERED:
            self.state = CELL_STATE_FLAGGED
        elif self.state == CELL_STATE_FLAGGED:
            self.state = CELL_STATE_QUESTION
        elif self.state == CELL_STATE_QUESTION:
            self.state = CELL_STATE_COVERED
            
    def is_covered(self):
        """是否未翻开"""
        return self.state == CELL_STATE_COVERED or self.state == CELL_STATE_QUESTION
        
    def is_flagged(self):
        """是否被标记为旗帜"""
        return self.state == CELL_STATE_FLAGGED
        
    def is_uncovered(self):
        """是否已翻开"""
        return self.state == CELL_STATE_UNCOVERED
        
    def draw(self, surface, x, y, font, game_lost=False, debug_mode=False):
        """
        绘制单元格（现代化液态玻璃风格）

        Args:
            surface: Pygame 表面
            x: 绘制的 x 坐标
            y: 绘制的 y 坐标
            font: 字体对象
            game_lost: 游戏是否失败
            debug_mode: 调试模式（显示所有地雷）
        """
        cell_rect = (x, y, CELL_SIZE, CELL_SIZE)
        center = (x + CELL_SIZE // 2, y + CELL_SIZE // 2)

        # 绘制未翻开的格子
        if self.state == CELL_STATE_COVERED or self.state == CELL_STATE_QUESTION:
            # 绘制阴影
            draw_shadow(surface, cell_rect, CELL_BORDER_RADIUS,
                       offset=(2, 2), blur=4, opacity=30)

            # 绘制3D按钮效果
            draw_3d_button(surface, cell_rect, CELL_COVERED_BG,
                          pressed=False, radius=CELL_BORDER_RADIUS)

            # 调试模式：显示地雷
            if debug_mode and self.is_mine:
                pygame.draw.circle(surface, (255, 100, 100, 150), center, CELL_SIZE // 5)

        # 绘制已翻开的格子
        elif self.state == CELL_STATE_UNCOVERED:
            # 绘制平面玻璃效果
            draw_rounded_rect(surface, CELL_UNCOVERED_BG, cell_rect,
                            CELL_BORDER_RADIUS, border_width=1,
                            border_color=CELL_UNCOVERED_BORDER)

            # 如果是地雷
            if self.is_mine:
                # 爆炸背景（如果游戏失败）
                if game_lost:
                    draw_rounded_rect(surface, EXPLOSION_COLOR + (200,), cell_rect,
                                    CELL_BORDER_RADIUS)

                # 绘制地雷图标
                draw_icon_mine(surface, center, CELL_SIZE, MINE_COLOR)

            # 如果有相邻地雷，显示数字
            elif self.adjacent_mines > 0:
                color = NUMBER_COLORS.get(self.adjacent_mines, TEXT_COLOR)
                text = font.render(str(self.adjacent_mines), True, color)
                text_rect = text.get_rect(center=center)
                surface.blit(text, text_rect)
        
        # 绘制旗帜标记
        if self.state == CELL_STATE_FLAGGED:
            draw_icon_flag(surface, center, int(CELL_SIZE * 0.6), FLAG_COLOR)

        # 绘制问号标记
        elif self.state == CELL_STATE_QUESTION:
            draw_icon_question(surface, center, int(CELL_SIZE * 0.7), TEXT_COLOR)
            
    def __repr__(self):
        """字符串表示"""
        if self.is_mine:
            return "*"
        elif self.adjacent_mines > 0:
            return str(self.adjacent_mines)
        else:
            return "."


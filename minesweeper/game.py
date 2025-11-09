"""
游戏主逻辑类
管理游戏状态、事件处理和渲染
"""

import pygame
import time
from .board import Board
from .constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, INFO_BAR_HEIGHT, INFO_BAR_PADDING, INFO_BAR_BORDER_RADIUS,
    CELL_SIZE, CELL_PADDING,
    BG_GRADIENT_TOP, BG_GRADIENT_BOTTOM, INFO_BAR_BG, TEXT_COLOR, TEXT_LIGHT,
    GAME_READY, GAME_PLAYING, GAME_WON, GAME_LOST,
    MOUSE_LEFT, MOUSE_RIGHT, MOUSE_MIDDLE,
    FONT_SIZE_MEDIUM, FONT_SIZE_CELL, FONT_SIZE_LARGE,
    DEBUG_MODE, DIFFICULTIES, DEFAULT_DIFFICULTY
)
from .ui_utils import draw_rounded_rect, draw_gradient_rect, draw_glass_rect, draw_shadow


class Game:
    """游戏主类"""
    
    def __init__(self, difficulty=DEFAULT_DIFFICULTY):
        """
        初始化游戏
        
        Args:
            difficulty: 难度级别 ('beginner', 'intermediate', 'expert')
        """
        self.difficulty = difficulty
        self.difficulty_config = DIFFICULTIES[difficulty]
        
        # 创建棋盘
        self.board = Board(
            self.difficulty_config['rows'],
            self.difficulty_config['cols'],
            self.difficulty_config['mines']
        )
        
        # 游戏状态
        self.state = GAME_READY
        self.start_time = None
        self.end_time = None
        
        # 计算窗口大小
        self.board_width = self.board.cols * CELL_SIZE
        self.board_height = self.board.rows * CELL_SIZE
        self.window_width = self.board_width + 40  # 左右各 20 像素边距
        self.window_height = self.board_height + INFO_BAR_HEIGHT + 40  # 上下边距
        
        # 棋盘绘制起始位置
        self.board_x = 20
        self.board_y = INFO_BAR_HEIGHT + 20
        
        # 字体
        self.font_medium = None
        self.font_cell = None
        
    def init_fonts(self):
        """初始化字体（需要在 pygame.init() 之后调用）"""
        # 使用自定义中文字体
        import os
        font_path = os.path.join(os.path.dirname(__file__), 'assets', 'fonts', 'HYWenHei-85W.ttf')
        try:
            self.font_medium = pygame.font.Font(font_path, FONT_SIZE_MEDIUM)
            self.font_cell = pygame.font.Font(font_path, FONT_SIZE_CELL)
        except:
            # 如果字体文件不存在，使用默认字体
            self.font_medium = pygame.font.Font(None, FONT_SIZE_MEDIUM)
            self.font_cell = pygame.font.Font(None, FONT_SIZE_CELL)
        
    def reset(self):
        """重置游戏"""
        self.board.reset()
        self.state = GAME_READY
        self.start_time = None
        self.end_time = None
        
    def start(self):
        """开始游戏"""
        if self.state == GAME_READY:
            self.state = GAME_PLAYING
            self.start_time = time.time()
            
    def get_elapsed_time(self):
        """获取已用时间（秒）"""
        if self.start_time is None:
            return 0
        if self.end_time is not None:
            return int(self.end_time - self.start_time)
        return int(time.time() - self.start_time)
        
    def get_remaining_mines(self):
        """获取剩余地雷数（总地雷数 - 已标记旗帜数）"""
        return self.board.num_mines - self.board.get_flag_count()
        
    def handle_click(self, pos, button):
        """
        处理鼠标点击
        
        Args:
            pos: 鼠标位置 (x, y)
            button: 鼠标按钮 (1=左键, 2=中键, 3=右键)
        """
        # 游戏结束后不处理点击
        if self.state == GAME_WON or self.state == GAME_LOST:
            return
            
        # 转换为棋盘坐标
        row, col = self._pos_to_cell(pos)
        if row is None or col is None:
            return
            
        # 左键：翻开格子
        if button == MOUSE_LEFT:
            self._handle_left_click(row, col)
            
        # 右键：标记旗帜
        elif button == MOUSE_RIGHT:
            self._handle_right_click(row, col)
            
        # 中键：和弦点击
        elif button == MOUSE_MIDDLE:
            self._handle_middle_click(row, col)
            
    def _handle_left_click(self, row, col):
        """处理左键点击"""
        # 开始游戏
        if self.state == GAME_READY:
            self.start()

        cell = self.board.get_cell(row, col)
        if not cell:
            return

        # 如果点击的是已翻开的格子，执行和弦点击
        if cell.is_uncovered() and cell.adjacent_mines > 0:
            # 和弦点击：如果周围标记的旗帜数等于地雷数，翻开周围所有未标记的格子
            hit_mine = self.board.chord_click(row, col)
            if hit_mine:
                # 触雷，游戏失败
                self.state = GAME_LOST
                self.end_time = time.time()
                self.board.reveal_all_mines()
            elif self.board.is_won():
                # 获胜
                self.state = GAME_WON
                self.end_time = time.time()
        else:
            # 翻开格子
            hit_mine = self.board.uncover_cell(row, col)

            if hit_mine:
                # 触雷，游戏失败
                self.state = GAME_LOST
                self.end_time = time.time()
                self.board.reveal_all_mines()
            elif self.board.is_won():
                # 获胜
                self.state = GAME_WON
                self.end_time = time.time()
            
    def _handle_right_click(self, row, col):
        """处理右键点击"""
        # 开始游戏
        if self.state == GAME_READY:
            self.start()
            
        # 切换旗帜
        self.board.toggle_flag(row, col)
        
        # 检查是否获胜
        if self.board.is_won():
            self.state = GAME_WON
            self.end_time = time.time()
            
    def _handle_middle_click(self, row, col):
        """处理中键点击（和弦点击）"""
        if self.state != GAME_PLAYING:
            return
            
        # 和弦点击
        hit_mine = self.board.chord_click(row, col)
        
        if hit_mine:
            # 触雷，游戏失败
            self.state = GAME_LOST
            self.end_time = time.time()
            self.board.reveal_all_mines()
        elif self.board.is_won():
            # 获胜
            self.state = GAME_WON
            self.end_time = time.time()
            
    def _pos_to_cell(self, pos):
        """
        将屏幕坐标转换为棋盘坐标
        
        Args:
            pos: 屏幕坐标 (x, y)
            
        Returns:
            (row, col) 或 (None, None)
        """
        x, y = pos
        
        # 检查是否在棋盘范围内
        if (x < self.board_x or x >= self.board_x + self.board_width or
            y < self.board_y or y >= self.board_y + self.board_height):
            return None, None
            
        # 计算行列
        col = (x - self.board_x) // CELL_SIZE
        row = (y - self.board_y) // CELL_SIZE
        
        # 边界检查
        if row < 0 or row >= self.board.rows or col < 0 or col >= self.board.cols:
            return None, None
            
        return row, col
        
    def draw(self, surface):
        """
        绘制游戏界面（现代化液态玻璃风格）

        Args:
            surface: Pygame 表面
        """
        # 绘制渐变背景
        draw_gradient_rect(surface, (0, 0, self.window_width, self.window_height),
                          BG_GRADIENT_TOP, BG_GRADIENT_BOTTOM)

        # 绘制信息栏
        self._draw_info_bar(surface)

        # 绘制棋盘边框
        self._draw_board_border(surface)

        # 绘制棋盘
        self._draw_board(surface)
        
    def _draw_info_bar(self, surface):
        """绘制信息栏（玻璃态效果）"""
        # 信息栏玻璃态背景
        margin = 20
        info_rect = (margin, margin,
                    self.window_width - margin * 2,
                    INFO_BAR_HEIGHT - margin * 2)

        # 绘制阴影
        draw_shadow(surface, info_rect, INFO_BAR_BORDER_RADIUS,
                   offset=(0, 4), blur=12, opacity=40)

        # 绘制玻璃效果
        draw_glass_rect(surface, info_rect, INFO_BAR_BORDER_RADIUS, opacity=200)

        # 计算文本位置
        y_center = margin + (INFO_BAR_HEIGHT - margin * 2) // 2

        # 剩余地雷数（左侧）
        mines_text = f"💣 {self.get_remaining_mines():03d}"
        mines_surface = self.font_medium.render(mines_text, True, TEXT_COLOR)
        mines_rect = mines_surface.get_rect(midleft=(margin + INFO_BAR_PADDING, y_center))
        surface.blit(mines_surface, mines_rect)

        # 计时器（右侧）
        time_text = f"⏱️  {self.get_elapsed_time():03d}"
        time_surface = self.font_medium.render(time_text, True, TEXT_COLOR)
        time_rect = time_surface.get_rect(midright=(self.window_width - margin - INFO_BAR_PADDING, y_center))
        surface.blit(time_surface, time_rect)

        # 游戏状态提示（中央）
        if self.state == GAME_WON:
            status_text = "🎉 胜利！"
            status_color = (50, 205, 50)  # 柠檬绿
        elif self.state == GAME_LOST:
            status_text = "💥 失败！"
            status_color = (255, 69, 58)  # 现代红色
        else:
            status_text = self.difficulty_config['name']
            status_color = TEXT_COLOR

        status_surface = self.font_medium.render(status_text, True, status_color)
        status_rect = status_surface.get_rect(center=(self.window_width // 2, y_center))
        surface.blit(status_surface, status_rect)
        
    def _draw_board_border(self, surface):
        """绘制棋盘边框（现代化玻璃效果）"""
        padding = 15
        border_rect = (
            self.board_x - padding,
            self.board_y - padding,
            self.board_width + padding * 2,
            self.board_height + padding * 2
        )

        # 绘制阴影
        draw_shadow(surface, border_rect, 15, offset=(0, 6), blur=15, opacity=50)

        # 绘制玻璃态边框
        draw_glass_rect(surface, border_rect, radius=15, opacity=160)
        
    def _draw_board(self, surface):
        """绘制棋盘"""
        game_lost = (self.state == GAME_LOST)
        
        for r in range(self.board.rows):
            for c in range(self.board.cols):
                cell = self.board.cells[r][c]
                x = self.board_x + c * CELL_SIZE
                y = self.board_y + r * CELL_SIZE
                cell.draw(surface, x, y, self.font_cell, game_lost, DEBUG_MODE)


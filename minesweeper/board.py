"""
棋盘类
管理扫雷游戏的棋盘逻辑
"""

import random
from .cell import Cell
from .constants import CELL_STATE_FLAGGED, CELL_STATE_UNCOVERED


class Board:
    """棋盘类"""
    
    def __init__(self, rows, cols, num_mines):
        """
        初始化棋盘
        
        Args:
            rows: 行数
            cols: 列数
            num_mines: 地雷数量
        """
        self.rows = rows
        self.cols = cols
        self.num_mines = num_mines
        self.cells = [[Cell(r, c) for c in range(cols)] for r in range(rows)]
        self.mines_placed = False
        self.first_click = True
        
    def reset(self):
        """重置棋盘"""
        for row in self.cells:
            for cell in row:
                cell.reset()
        self.mines_placed = False
        self.first_click = True
        
    def place_mines(self, exclude_row, exclude_col):
        """
        放置地雷（确保第一次点击的位置及其周围不是地雷）
        
        Args:
            exclude_row: 排除的行（第一次点击的位置）
            exclude_col: 排除的列（第一次点击的位置）
        """
        if self.mines_placed:
            return
            
        # 获取所有可以放置地雷的位置
        available_positions = []
        for r in range(self.rows):
            for c in range(self.cols):
                # 排除第一次点击的位置及其周围 3x3 区域
                if abs(r - exclude_row) <= 1 and abs(c - exclude_col) <= 1:
                    continue
                available_positions.append((r, c))
        
        # 随机选择地雷位置
        mine_positions = random.sample(available_positions, 
                                      min(self.num_mines, len(available_positions)))
        
        # 放置地雷
        for r, c in mine_positions:
            self.cells[r][c].is_mine = True
            
        # 计算每个格子周围的地雷数
        self._calculate_adjacent_mines()
        self.mines_placed = True
        
    def _calculate_adjacent_mines(self):
        """计算每个格子周围的地雷数量"""
        for r in range(self.rows):
            for c in range(self.cols):
                if not self.cells[r][c].is_mine:
                    count = 0
                    for dr in [-1, 0, 1]:
                        for dc in [-1, 0, 1]:
                            if dr == 0 and dc == 0:
                                continue
                            nr, nc = r + dr, c + dc
                            if self._is_valid(nr, nc) and self.cells[nr][nc].is_mine:
                                count += 1
                    self.cells[r][c].adjacent_mines = count
                    
    def _is_valid(self, row, col):
        """检查坐标是否有效"""
        return 0 <= row < self.rows and 0 <= col < self.cols
        
    def get_cell(self, row, col):
        """获取指定位置的单元格"""
        if self._is_valid(row, col):
            return self.cells[row][col]
        return None
        
    def uncover_cell(self, row, col):
        """
        翻开指定位置的单元格
        
        Args:
            row: 行号
            col: 列号
            
        Returns:
            bool: 是否触雷
        """
        cell = self.get_cell(row, col)
        if not cell or not cell.is_covered():
            return False
            
        # 第一次点击时放置地雷
        if self.first_click:
            self.place_mines(row, col)
            self.first_click = False
            
        # 翻开单元格
        cell.uncover()
        
        # 如果是地雷，返回 True
        if cell.is_mine:
            return True
            
        # 如果周围没有地雷，递归翻开周围的格子
        if cell.adjacent_mines == 0:
            self._uncover_adjacent(row, col)
            
        return False
        
    def _uncover_adjacent(self, row, col):
        """递归翻开周围的空白格子"""
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                nr, nc = row + dr, col + dc
                if self._is_valid(nr, nc):
                    cell = self.cells[nr][nc]
                    if cell.is_covered() and not cell.is_flagged():
                        cell.uncover()
                        # 如果相邻格子也是空白，继续递归
                        if cell.adjacent_mines == 0:
                            self._uncover_adjacent(nr, nc)
                            
    def toggle_flag(self, row, col):
        """
        切换旗帜标记
        
        Args:
            row: 行号
            col: 列号
        """
        cell = self.get_cell(row, col)
        if cell and not cell.is_uncovered():
            cell.toggle_flag()
            
    def chord_click(self, row, col):
        """
        和弦点击（双击/中键）：如果周围标记的旗帜数等于地雷数，翻开周围所有未标记的格子
        
        Args:
            row: 行号
            col: 列号
            
        Returns:
            bool: 是否触雷
        """
        cell = self.get_cell(row, col)
        if not cell or not cell.is_uncovered() or cell.adjacent_mines == 0:
            return False
            
        # 统计周围的旗帜数
        flag_count = 0
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                nr, nc = row + dr, col + dc
                if self._is_valid(nr, nc) and self.cells[nr][nc].is_flagged():
                    flag_count += 1
                    
        # 如果旗帜数等于地雷数，翻开周围所有未标记的格子
        if flag_count == cell.adjacent_mines:
            for dr in [-1, 0, 1]:
                for dc in [-1, 0, 1]:
                    if dr == 0 and dc == 0:
                        continue
                    nr, nc = row + dr, col + dc
                    if self._is_valid(nr, nc):
                        neighbor = self.cells[nr][nc]
                        if neighbor.is_covered() and not neighbor.is_flagged():
                            if self.uncover_cell(nr, nc):
                                return True  # 触雷
        return False
        
    def get_flag_count(self):
        """获取当前标记的旗帜数量"""
        count = 0
        for row in self.cells:
            for cell in row:
                if cell.is_flagged():
                    count += 1
        return count
        
    def get_uncovered_count(self):
        """获取已翻开的格子数量"""
        count = 0
        for row in self.cells:
            for cell in row:
                if cell.is_uncovered():
                    count += 1
        return count
        
    def is_won(self):
        """检查是否获胜（所有非地雷格子都已翻开）"""
        total_cells = self.rows * self.cols
        target_uncovered = total_cells - self.num_mines
        return self.get_uncovered_count() == target_uncovered
        
    def reveal_all_mines(self):
        """揭示所有地雷（游戏结束时）"""
        for row in self.cells:
            for cell in row:
                if cell.is_mine:
                    cell.uncover()
                    
    def __repr__(self):
        """字符串表示（用于调试）"""
        result = []
        for row in self.cells:
            result.append(" ".join(str(cell) for cell in row))
        return "\n".join(result)


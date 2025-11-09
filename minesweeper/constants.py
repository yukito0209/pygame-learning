"""
游戏常量配置
包含窗口尺寸、颜色、难度设置等
"""

# 窗口设置
WINDOW_WIDTH = 1920
WINDOW_HEIGHT = 1080
FPS = 60

# 颜色定义 (R, G, B) 或 (R, G, B, A)
# 现代化液态玻璃风格配色方案

# 背景渐变色（从上到下）
BG_GRADIENT_TOP = (240, 248, 255)      # 淡蓝色
BG_GRADIENT_BOTTOM = (230, 240, 250)   # 更深的淡蓝色

# 玻璃态效果颜色（带透明度）
GLASS_WHITE = (255, 255, 255, 180)     # 半透明白色
GLASS_LIGHT = (255, 255, 255, 120)     # 更透明的白色
GLASS_DARK = (200, 210, 220, 150)      # 半透明灰蓝色

# 界面元素颜色
INFO_BAR_BG = (255, 255, 255, 200)     # 信息栏背景（玻璃态）
BORDER_LIGHT = (255, 255, 255, 180)    # 边框高光
BORDER_SHADOW = (180, 190, 200, 100)   # 边框阴影

# 单元格颜色（现代化）
CELL_COVERED_BG = (245, 250, 255, 220)      # 未翻开格子背景
CELL_COVERED_BORDER = (200, 215, 230, 180)  # 未翻开格子边框
CELL_UNCOVERED_BG = (255, 255, 255, 180)    # 已翻开格子背景
CELL_UNCOVERED_BORDER = (220, 230, 240, 150) # 已翻开格子边框
CELL_HOVER = (230, 240, 255, 200)           # 鼠标悬停效果

# 数字颜色（现代化，更柔和）
NUMBER_COLORS = {
    1: (65, 105, 225),       # 皇家蓝
    2: (50, 205, 50),        # 柠檬绿
    3: (255, 99, 71),        # 番茄红
    4: (138, 43, 226),       # 蓝紫色
    5: (255, 140, 0),        # 深橙色
    6: (0, 191, 255),        # 深天蓝
    7: (75, 0, 130),         # 靛蓝
    8: (128, 128, 128),      # 灰色
}

# 特殊颜色
FLAG_COLOR = (255, 69, 58)              # 现代红色（iOS风格）
FLAG_POLE = (100, 100, 100)             # 旗杆颜色
MINE_COLOR = (50, 50, 50)               # 地雷颜色
MINE_HIGHLIGHT = (255, 215, 0)          # 地雷高光（金色）
EXPLOSION_COLOR = (255, 59, 48)         # 爆炸红色
TEXT_COLOR = (60, 60, 67)               # 深灰色文字（iOS风格）
TEXT_LIGHT = (142, 142, 147)            # 浅灰色文字

# 阴影颜色
SHADOW_LIGHT = (0, 0, 0, 30)            # 轻阴影
SHADOW_MEDIUM = (0, 0, 0, 50)           # 中等阴影
SHADOW_HEAVY = (0, 0, 0, 80)            # 重阴影

# 单元格设置
CELL_SIZE = 50  # 每个格子的像素大小（增大以适应1920x1080）
CELL_PADDING = 4  # 格子之间的间距
CELL_BORDER_RADIUS = 8  # 圆角半径

# 信息栏设置
INFO_BAR_HEIGHT = 100
INFO_BAR_PADDING = 20
INFO_BAR_BORDER_RADIUS = 20  # 信息栏圆角

# 难度设置
DIFFICULTIES = {
    'beginner': {
        'name': '初级',
        'rows': 9,
        'cols': 9,
        'mines': 10,
    },
    'intermediate': {
        'name': '中级',
        'rows': 16,
        'cols': 16,
        'mines': 40,
    },
    'expert': {
        'name': '高级',
        'rows': 16,
        'cols': 30,
        'mines': 99,
    },
}

# 默认难度
DEFAULT_DIFFICULTY = 'beginner'

# 游戏状态
GAME_READY = 0      # 准备开始
GAME_PLAYING = 1    # 游戏进行中
GAME_WON = 2        # 游戏胜利
GAME_LOST = 3       # 游戏失败

# 单元格状态
CELL_STATE_COVERED = 0      # 未翻开
CELL_STATE_UNCOVERED = 1    # 已翻开
CELL_STATE_FLAGGED = 2      # 已标记旗帜
CELL_STATE_QUESTION = 3     # 问号标记

# 鼠标按钮
MOUSE_LEFT = 1
MOUSE_MIDDLE = 2
MOUSE_RIGHT = 3

# 字体设置
FONT_NAME = None  # None 使用系统默认字体
FONT_SIZE_LARGE = 36
FONT_SIZE_MEDIUM = 24
FONT_SIZE_SMALL = 18
FONT_SIZE_CELL = 20

# MacBook 优化设置
ENABLE_RETINA = True  # 支持 Retina 显示屏
ENABLE_VSYNC = True   # 垂直同步，减少撕裂

# 音效设置（预留）
ENABLE_SOUND = False
SOUND_VOLUME = 0.5

# 动画设置
ANIMATION_SPEED = 5  # 动画速度（帧数）
ENABLE_ANIMATION = True

# 调试模式
DEBUG_MODE = False  # 设置为 True 可以看到所有地雷位置


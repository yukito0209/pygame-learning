"""
扫雷游戏主程序
适配 MacBook 的 Pygame 扫雷游戏
"""

import pygame
import sys
from .game import Game
from .constants import FPS, DEFAULT_DIFFICULTY


def main():
    """主函数"""
    # 初始化 Pygame
    pygame.init()
    
    # 创建游戏实例
    game = Game(DEFAULT_DIFFICULTY)
    game.init_fonts()
    
    # 创建窗口
    screen = pygame.display.set_mode((game.window_width, game.window_height))
    pygame.display.set_caption(f"扫雷 - {game.difficulty_config['name']}")
    
    # 创建时钟对象
    clock = pygame.time.Clock()
    
    # 游戏主循环
    running = True
    while running:
        # 处理事件
        for event in pygame.event.get():
            # 退出事件
            if event.type == pygame.QUIT:
                running = False
                
            # 鼠标点击事件
            elif event.type == pygame.MOUSEBUTTONDOWN:
                game.handle_click(event.pos, event.button)
                
            # 键盘事件
            elif event.type == pygame.KEYDOWN:
                # R 键：重新开始
                if event.key == pygame.K_r:
                    game.reset()
                    
                # ESC 键：退出
                elif event.key == pygame.K_ESCAPE:
                    running = False
                    
                # 数字键：切换难度
                elif event.key == pygame.K_1:
                    game = Game('beginner')
                    game.init_fonts()
                    screen = pygame.display.set_mode((game.window_width, game.window_height))
                    pygame.display.set_caption(f"扫雷 - {game.difficulty_config['name']}")
                    
                elif event.key == pygame.K_2:
                    game = Game('intermediate')
                    game.init_fonts()
                    screen = pygame.display.set_mode((game.window_width, game.window_height))
                    pygame.display.set_caption(f"扫雷 - {game.difficulty_config['name']}")
                    
                elif event.key == pygame.K_3:
                    game = Game('expert')
                    game.init_fonts()
                    screen = pygame.display.set_mode((game.window_width, game.window_height))
                    pygame.display.set_caption(f"扫雷 - {game.difficulty_config['name']}")
        
        # 绘制游戏
        game.draw(screen)
        
        # 更新显示
        pygame.display.flip()
        
        # 控制帧率
        clock.tick(FPS)
    
    # 退出游戏
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()


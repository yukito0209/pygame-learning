#!/usr/bin/env python3
"""
扫雷游戏启动脚本
直接运行此文件即可开始游戏
"""

from minesweeper.main import main

if __name__ == "__main__":
    print("=" * 50)
    print("🎮 扫雷游戏 - Pygame 版本")
    print("=" * 50)
    print("\n游戏操作说明：")
    print("  🖱️  左键：翻开格子")
    print("  🖱️  右键：标记/取消标记旗帜")
    print("  🖱️  中键：和弦点击（快速翻开）")
    print("\n键盘快捷键：")
    print("  R：重新开始")
    print("  1：切换到初级难度 (9x9, 10个地雷)")
    print("  2：切换到中级难度 (16x16, 40个地雷)")
    print("  3：切换到高级难度 (16x30, 99个地雷)")
    print("  ESC：退出游戏")
    print("\n" + "=" * 50)
    print("游戏即将启动...\n")
    
    main()


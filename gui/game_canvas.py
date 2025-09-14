# 五子棋游戏画布

import tkinter as tk
from tkinter import messagebox
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.constants import *

class GameCanvas:
    """游戏画布类，负责绘制棋盘和处理交互"""
    
    def __init__(self, parent, game_controller):
        self.parent = parent
        self.game_controller = game_controller
        
        # 创建画布
        canvas_width = BOARD_SIZE * CELL_SIZE + 2 * BOARD_MARGIN
        canvas_height = BOARD_SIZE * CELL_SIZE + 2 * BOARD_MARGIN
        
        self.canvas = tk.Canvas(
            parent,
            width=canvas_width,
            height=canvas_height,
            bg=COLOR_BOARD,
            highlightthickness=0
        )
        
        # 绑定鼠标事件
        self.canvas.bind("<Button-1>", self.on_click)
        self.canvas.bind("<Motion>", self.on_mouse_move)
        
        # 存储绘制对象的ID
        self.stone_objects = {}  # {(row, col): canvas_object_id}
        self.highlight_object = None
        self.last_move_highlight = None
        
        self.draw_board()
        
    def draw_board(self):
        """绘制棋盘"""
        self.canvas.delete("all")
        self.stone_objects.clear()
        
        # 绘制棋盘线条
        for i in range(BOARD_SIZE):
            # 垂直线
            x = BOARD_MARGIN + i * CELL_SIZE
            self.canvas.create_line(
                x, BOARD_MARGIN,
                x, BOARD_MARGIN + (BOARD_SIZE - 1) * CELL_SIZE,
                fill=COLOR_LINE, width=1
            )
            
            # 水平线
            y = BOARD_MARGIN + i * CELL_SIZE
            self.canvas.create_line(
                BOARD_MARGIN, y,
                BOARD_MARGIN + (BOARD_SIZE - 1) * CELL_SIZE, y,
                fill=COLOR_LINE, width=1
            )
        
        # 绘制天元和星位
        self.draw_star_points()
        
    def draw_star_points(self):
        """绘制星位点"""
        star_positions = [
            (3, 3), (3, 11), (11, 3), (11, 11),  # 四个角的星位
            (7, 7)  # 天元
        ]
        
        for row, col in star_positions:
            x = BOARD_MARGIN + col * CELL_SIZE
            y = BOARD_MARGIN + row * CELL_SIZE
            self.canvas.create_oval(
                x - 3, y - 3, x + 3, y + 3,
                fill=COLOR_LINE, outline=COLOR_LINE
            )
    
    def draw_stone(self, row, col, color):
        """绘制棋子"""
        x = BOARD_MARGIN + col * CELL_SIZE
        y = BOARD_MARGIN + row * CELL_SIZE
        radius = CELL_SIZE // 2 - 2
        
        # 删除原有棋子（如果存在）
        if (row, col) in self.stone_objects:
            self.canvas.delete(self.stone_objects[(row, col)])
        
        # 绘制棋子
        stone_color = COLOR_BLACK if color == BLACK else COLOR_WHITE
        outline_color = COLOR_LINE if color == WHITE else COLOR_BLACK
        
        stone_id = self.canvas.create_oval(
            x - radius, y - radius,
            x + radius, y + radius,
            fill=stone_color,
            outline=outline_color,
            width=1
        )
        
        self.stone_objects[(row, col)] = stone_id
        
    def highlight_last_move(self, row, col):
        """高亮显示最后一步落子"""
        # 清除之前的高亮
        if self.last_move_highlight:
            self.canvas.delete(self.last_move_highlight)
        
        x = BOARD_MARGIN + col * CELL_SIZE
        y = BOARD_MARGIN + row * CELL_SIZE
        radius = 6
        
        self.last_move_highlight = self.canvas.create_oval(
            x - radius, y - radius,
            x + radius, y + radius,
            fill="", outline=COLOR_HIGHLIGHT,
            width=2
        )
    
    def clear_highlight(self):
        """清除高亮显示"""
        if self.highlight_object:
            self.canvas.delete(self.highlight_object)
            self.highlight_object = None
            
        if self.last_move_highlight:
            self.canvas.delete(self.last_move_highlight)
            self.last_move_highlight = None
    
    def update_display(self, board):
        """更新显示"""
        # 重新绘制所有棋子
        for row in range(board.size):
            for col in range(board.size):
                cell = board.get_cell(row, col)
                if cell != EMPTY:
                    self.draw_stone(row, col, cell)
        
        # 高亮最后一步
        last_move = board.get_last_move()
        if last_move:
            row, col, _ = last_move
            self.highlight_last_move(row, col)
    
    def pixel_to_board(self, x, y):
        """将像素坐标转换为棋盘坐标"""
        col = round((x - BOARD_MARGIN) / CELL_SIZE)
        row = round((y - BOARD_MARGIN) / CELL_SIZE)
        
        # 检查坐标是否在有效范围内
        if 0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE:
            return row, col
        return None, None
    
    def board_to_pixel(self, row, col):
        """将棋盘坐标转换为像素坐标"""
        x = BOARD_MARGIN + col * CELL_SIZE
        y = BOARD_MARGIN + row * CELL_SIZE
        return x, y
    
    def on_click(self, event):
        """处理鼠标点击事件"""
        row, col = self.pixel_to_board(event.x, event.y)
        if row is not None and col is not None:
            self.game_controller.on_board_click(row, col)
    
    def on_mouse_move(self, event):
        """处理鼠标移动事件"""
        row, col = self.pixel_to_board(event.x, event.y)
        
        # 清除之前的预览高亮
        if self.highlight_object:
            self.canvas.delete(self.highlight_object)
            self.highlight_object = None
        
        # 如果鼠标在有效位置且该位置为空，显示预览
        if (row is not None and col is not None and 
            self.game_controller.board.is_valid_move(row, col)):
            
            x, y = self.board_to_pixel(row, col)
            radius = CELL_SIZE // 2 - 2
            
            # 获取当前玩家颜色
            current_player = self.game_controller.get_current_player()
            if current_player and current_player.is_human:
                preview_color = COLOR_BLACK if current_player.color == BLACK else COLOR_WHITE
                
                self.highlight_object = self.canvas.create_oval(
                    x - radius, y - radius,
                    x + radius, y + radius,
                    fill="", outline=preview_color,
                    width=2, dash=(5, 5)
                )
    
    def get_canvas(self):
        """获取画布对象"""
        return self.canvas
    
    def pack(self, **kwargs):
        """打包画布"""
        self.canvas.pack(**kwargs)
        
    def grid(self, **kwargs):
        """网格布局画布"""
        self.canvas.grid(**kwargs)
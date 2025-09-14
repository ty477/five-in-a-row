# 五子棋棋盘类

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.constants import *

class Board:
    """五子棋棋盘类"""
    
    def __init__(self):
        """初始化棋盘"""
        self.size = BOARD_SIZE
        self.board = [[EMPTY for _ in range(self.size)] for _ in range(self.size)]
        self.move_history = []  # 记录落子历史
        
    def reset(self):
        """重置棋盘"""
        self.board = [[EMPTY for _ in range(self.size)] for _ in range(self.size)]
        self.move_history = []
        
    def is_valid_move(self, row, col):
        """检查落子是否有效"""
        if not (0 <= row < self.size and 0 <= col < self.size):
            return False
        return self.board[row][col] == EMPTY
        
    def make_move(self, row, col, player):
        """落子"""
        if not self.is_valid_move(row, col):
            return False
            
        self.board[row][col] = player
        self.move_history.append((row, col, player))
        return True
        
    def undo_move(self):
        """悔棋"""
        if not self.move_history:
            return False
            
        row, col, player = self.move_history.pop()
        self.board[row][col] = EMPTY
        return True
        
    def get_cell(self, row, col):
        """获取指定位置的棋子"""
        if 0 <= row < self.size and 0 <= col < self.size:
            return self.board[row][col]
        return None
        
    def is_full(self):
        """检查棋盘是否已满"""
        for row in self.board:
            if EMPTY in row:
                return False
        return True
        
    def get_empty_cells(self):
        """获取所有空位置"""
        empty_cells = []
        for row in range(self.size):
            for col in range(self.size):
                if self.board[row][col] == EMPTY:
                    empty_cells.append((row, col))
        return empty_cells
        
    def get_last_move(self):
        """获取最后一步落子"""
        if self.move_history:
            return self.move_history[-1]
        return None
        
    def copy(self):
        """创建棋盘副本"""
        new_board = Board()
        new_board.board = [row[:] for row in self.board]
        new_board.move_history = self.move_history[:]
        return new_board
        
    def __str__(self):
        """打印棋盘（用于调试）"""
        result = "  "
        for i in range(self.size):
            result += f"{i:2d}"
        result += "\n"
        
        for i in range(self.size):
            result += f"{i:2d}"
            for j in range(self.size):
                if self.board[i][j] == EMPTY:
                    result += " ."
                elif self.board[i][j] == BLACK:
                    result += " ●"
                else:
                    result += " ○"
            result += "\n"
        return result
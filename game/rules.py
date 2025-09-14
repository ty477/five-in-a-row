# 五子棋游戏规则

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.constants import *

class GameRules:
    """五子棋游戏规则类"""
    
    @staticmethod
    def check_winner(board, row, col, player):
        """检查指定位置落子后是否获胜"""
        directions = [
            (0, 1),   # 水平
            (1, 0),   # 垂直
            (1, 1),   # 主对角线
            (1, -1)   # 副对角线
        ]
        
        for dr, dc in directions:
            count = 1  # 包含当前落子
            
            # 向一个方向检查
            r, c = row + dr, col + dc
            while (0 <= r < board.size and 0 <= c < board.size and 
                   board.get_cell(r, c) == player):
                count += 1
                r += dr
                c += dc
                
            # 向相反方向检查
            r, c = row - dr, col - dc
            while (0 <= r < board.size and 0 <= c < board.size and 
                   board.get_cell(r, c) == player):
                count += 1
                r -= dr
                c -= dc
                
            if count >= 5:
                return True
                
        return False
    
    @staticmethod
    def get_game_state(board):
        """获取当前游戏状态"""
        # 检查最后一步落子是否导致胜利
        last_move = board.get_last_move()
        if last_move:
            row, col, player = last_move
            if GameRules.check_winner(board, row, col, player):
                return GAME_BLACK_WIN if player == BLACK else GAME_WHITE_WIN
        
        # 检查是否平局
        if board.is_full():
            return GAME_DRAW
            
        return GAME_ONGOING
    
    @staticmethod
    def get_line_count(board, row, col, player, direction):
        """获取指定方向上连续棋子的数量"""
        dr, dc = direction
        count = 1  # 包含当前位置
        
        # 向一个方向计数
        r, c = row + dr, col + dc
        while (0 <= r < board.size and 0 <= c < board.size and 
               board.get_cell(r, c) == player):
            count += 1
            r += dr
            c += dc
            
        # 向相反方向计数
        r, c = row - dr, col - dc
        while (0 <= r < board.size and 0 <= c < board.size and 
               board.get_cell(r, c) == player):
            count += 1
            r -= dr
            c -= dc
            
        return count
    
    @staticmethod
    def evaluate_position(board, row, col, player):
        """评估指定位置对指定玩家的价值"""
        if not board.is_valid_move(row, col):
            return 0
            
        # 临时落子
        board.make_move(row, col, player)
        
        score = 0
        directions = [(0, 1), (1, 0), (1, 1), (1, -1)]
        
        for direction in directions:
            line_count = GameRules.get_line_count(board, row, col, player, direction)
            
            # 根据连子数量给分
            if line_count >= 5:
                score += 100000  # 获胜
            elif line_count == 4:
                score += 10000   # 四子连珠
            elif line_count == 3:
                score += 1000    # 三子连珠
            elif line_count == 2:
                score += 100     # 二子连珠
            else:
                score += 10      # 单子
        
        # 撤销临时落子
        board.undo_move()
        
        return score
    
    @staticmethod
    def is_forbidden_move(board, row, col, player):
        """检查是否为禁手（简化版本，暂不实现复杂禁手规则）"""
        # 在简化版本中，我们不实现复杂的禁手规则
        # 只检查基本的有效性
        return not board.is_valid_move(row, col)
    
    @staticmethod
    def get_winning_moves(board, player):
        """获取所有能够获胜的落子位置"""
        winning_moves = []
        
        for row in range(board.size):
            for col in range(board.size):
                if board.is_valid_move(row, col):
                    if GameRules.check_winner_if_move(board, row, col, player):
                        winning_moves.append((row, col))
                        
        return winning_moves
    
    @staticmethod
    def check_winner_if_move(board, row, col, player):
        """检查如果在指定位置落子是否会获胜"""
        # 临时落子
        board.make_move(row, col, player)
        is_winner = GameRules.check_winner(board, row, col, player)
        # 撤销落子
        board.undo_move()
        
        return is_winner
# 五子棋主窗口

import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.constants import *
from game.board import Board
from game.player import HumanPlayer, AIPlayer
from game.rules import GameRules
from gui.game_canvas import GameCanvas

class GameController:
    """游戏控制器"""
    
    def __init__(self):
        self.board = Board()
        self.players = [None, None]  # [黑棋玩家, 白棋玩家]
        self.current_player_index = 0  # 0表示黑棋，1表示白棋
        self.game_state = GAME_ONGOING
        self.canvas = None
        
    def setup_game(self, black_player, white_player):
        """设置游戏"""
        self.players[0] = black_player  # 黑棋
        self.players[1] = white_player  # 白棋
        self.current_player_index = 0
        self.game_state = GAME_ONGOING
        self.board.reset()
        
    def get_current_player(self):
        """获取当前玩家"""
        return self.players[self.current_player_index]
        
    def switch_player(self):
        """切换玩家"""
        self.current_player_index = 1 - self.current_player_index
        
    def on_board_click(self, row, col):
        """处理棋盘点击事件"""
        if self.game_state != GAME_ONGOING:
            return
            
        current_player = self.get_current_player()
        if not current_player or not current_player.is_human:
            return
            
        if self.make_move(row, col):
            self.check_game_end()
            if self.game_state == GAME_ONGOING:
                self.switch_player()
                self.process_ai_move()
                
    def make_move(self, row, col):
        """执行落子"""
        current_player = self.get_current_player()
        if not current_player:
            return False
            
        if self.board.make_move(row, col, current_player.color):
            if self.canvas:
                self.canvas.update_display(self.board)
            return True
        return False
        
    def process_ai_move(self):
        """处理AI落子"""
        if self.game_state != GAME_ONGOING:
            return
            
        current_player = self.get_current_player()
        if current_player and not current_player.is_human:
            # AI思考
            move = current_player.get_move(self.board)
            if move:
                row, col = move
                if self.make_move(row, col):
                    self.check_game_end()
                    if self.game_state == GAME_ONGOING:
                        self.switch_player()
                        
    def check_game_end(self):
        """检查游戏是否结束"""
        self.game_state = GameRules.get_game_state(self.board)
        
    def undo_move(self):
        """悔棋"""
        if self.board.move_history:
            # 如果对手是AI，需要悔两步
            steps_to_undo = 1
            current_player = self.get_current_player()
            if current_player and not current_player.is_human:
                steps_to_undo = 2
                
            for _ in range(min(steps_to_undo, len(self.board.move_history))):
                if self.board.undo_move():
                    self.switch_player()
                    
            self.game_state = GAME_ONGOING
            if self.canvas:
                self.canvas.update_display(self.board)
                
    def restart_game(self):
        """重新开始游戏"""
        self.board.reset()
        self.current_player_index = 0
        self.game_state = GAME_ONGOING
        if self.canvas:
            self.canvas.draw_board()

class MainWindow:
    """主窗口类"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("五子棋游戏")
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.root.resizable(False, False)
        
        # 游戏控制器
        self.controller = GameController()
        
        # 创建界面
        self.create_widgets()
        self.setup_default_game()
        
    def create_widgets(self):
        """创建界面组件"""
        # 主框架
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # 游戏区域
        game_frame = ttk.Frame(main_frame)
        game_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # 创建游戏画布
        self.canvas = GameCanvas(game_frame, self.controller)
        self.controller.canvas = self.canvas
        self.canvas.pack()
        
        # 控制面板
        control_frame = ttk.Frame(main_frame)
        control_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=(10, 0))
        
        # 游戏信息
        info_frame = ttk.LabelFrame(control_frame, text="游戏信息")
        info_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.status_label = ttk.Label(info_frame, text="黑棋先行", font=("Arial", 12))
        self.status_label.pack(pady=5)
        
        self.turn_label = ttk.Label(info_frame, text="轮到：黑棋", font=("Arial", 10))
        self.turn_label.pack(pady=2)
        
        # 游戏控制
        control_buttons_frame = ttk.LabelFrame(control_frame, text="游戏控制")
        control_buttons_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Button(control_buttons_frame, text="重新开始", 
                  command=self.restart_game).pack(fill=tk.X, pady=2)
        ttk.Button(control_buttons_frame, text="悔棋", 
                  command=self.undo_move).pack(fill=tk.X, pady=2)
        ttk.Button(control_buttons_frame, text="退出", 
                  command=self.quit_game).pack(fill=tk.X, pady=2)
        
        # 游戏设置
        settings_frame = ttk.LabelFrame(control_frame, text="游戏设置")
        settings_frame.pack(fill=tk.X, pady=(0, 10))
        
        # 游戏模式
        ttk.Label(settings_frame, text="游戏模式:").pack(anchor=tk.W)
        self.mode_var = tk.StringVar(value="人机对战")
        mode_combo = ttk.Combobox(settings_frame, textvariable=self.mode_var,
                                 values=["人机对战", "人人对战"], state="readonly")
        mode_combo.pack(fill=tk.X, pady=2)
        mode_combo.bind("<<ComboboxSelected>>", self.on_mode_change)
        
        # AI难度
        self.ai_frame = ttk.Frame(settings_frame)
        self.ai_frame.pack(fill=tk.X, pady=2)
        
        ttk.Label(self.ai_frame, text="AI难度:").pack(anchor=tk.W)
        self.difficulty_var = tk.StringVar(value="中等")
        difficulty_combo = ttk.Combobox(self.ai_frame, textvariable=self.difficulty_var,
                                       values=["简单", "中等", "困难"], state="readonly")
        difficulty_combo.pack(fill=tk.X, pady=2)
        difficulty_combo.bind("<<ComboboxSelected>>", self.on_difficulty_change)
        
        # 游戏统计
        stats_frame = ttk.LabelFrame(control_frame, text="游戏统计")
        stats_frame.pack(fill=tk.X)
        
        self.moves_label = ttk.Label(stats_frame, text="步数: 0")
        self.moves_label.pack(anchor=tk.W, pady=2)
        
        # 启动更新循环
        self.update_status()
        
    def setup_default_game(self):
        """设置默认游戏"""
        black_player = HumanPlayer(BLACK, "玩家")
        white_player = AIPlayer(WHITE, AI_MEDIUM, "电脑")
        self.controller.setup_game(black_player, white_player)
        
    def on_mode_change(self, event=None):
        """游戏模式改变"""
        mode = self.mode_var.get()
        
        if mode == "人机对战":
            self.ai_frame.pack(fill=tk.X, pady=2)
            black_player = HumanPlayer(BLACK, "玩家")
            difficulty = self.get_ai_difficulty()
            white_player = AIPlayer(WHITE, difficulty, "电脑")
        else:  # 人人对战
            self.ai_frame.pack_forget()
            black_player = HumanPlayer(BLACK, "玩家1")
            white_player = HumanPlayer(WHITE, "玩家2")
            
        self.controller.setup_game(black_player, white_player)
        self.canvas.draw_board()
        
    def on_difficulty_change(self, event=None):
        """AI难度改变"""
        if self.mode_var.get() == "人机对战":
            difficulty = self.get_ai_difficulty()
            # 更新AI玩家难度
            for player in self.controller.players:
                if player and not player.is_human:
                    player.set_difficulty(difficulty)
                    
    def get_ai_difficulty(self):
        """获取AI难度设置"""
        difficulty_map = {
            "简单": AI_EASY,
            "中等": AI_MEDIUM,
            "困难": AI_HARD
        }
        return difficulty_map.get(self.difficulty_var.get(), AI_MEDIUM)
        
    def restart_game(self):
        """重新开始游戏"""
        self.controller.restart_game()
        self.update_status()
        
    def undo_move(self):
        """悔棋"""
        if not self.controller.board.move_history:
            messagebox.showinfo("提示", "没有可以悔棋的步数！")
            return
            
        self.controller.undo_move()
        self.update_status()
        
    def quit_game(self):
        """退出游戏"""
        if messagebox.askokcancel("退出", "确定要退出游戏吗？"):
            self.root.quit()
            
    def update_status(self):
        """更新状态显示"""
        # 更新步数
        move_count = len(self.controller.board.move_history)
        self.moves_label.config(text=f"步数: {move_count}")
        
        # 更新游戏状态
        if self.controller.game_state == GAME_ONGOING:
            current_player = self.controller.get_current_player()
            if current_player:
                color_name = "黑棋" if current_player.color == BLACK else "白棋"
                player_type = "人类" if current_player.is_human else "AI"
                self.status_label.config(text=f"游戏进行中")
                self.turn_label.config(text=f"轮到：{color_name}({player_type})")
        elif self.controller.game_state == GAME_BLACK_WIN:
            self.status_label.config(text="黑棋获胜！")
            self.turn_label.config(text="游戏结束")
            messagebox.showinfo("游戏结束", "黑棋获胜！")
        elif self.controller.game_state == GAME_WHITE_WIN:
            self.status_label.config(text="白棋获胜！")
            self.turn_label.config(text="游戏结束")
            messagebox.showinfo("游戏结束", "白棋获胜！")
        elif self.controller.game_state == GAME_DRAW:
            self.status_label.config(text="平局")
            self.turn_label.config(text="游戏结束")
            messagebox.showinfo("游戏结束", "平局！")
            
        # 如果是AI回合，处理AI落子
        if (self.controller.game_state == GAME_ONGOING and 
            self.controller.get_current_player() and 
            not self.controller.get_current_player().is_human):
            self.root.after(500, self.controller.process_ai_move)  # 延迟500ms让AI思考
            
        # 继续更新循环
        self.root.after(100, self.update_status)
        
    def run(self):
        """运行游戏"""
        self.root.mainloop()
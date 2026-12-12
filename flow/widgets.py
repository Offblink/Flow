"""自绘按钮。"""

import tkinter as tk


class ModernButton(tk.Frame):
    """现代化按钮组件"""
    def __init__(self, parent, text, command, bg_color, fg_color="white", width=120, height=40, **kwargs):
        super().__init__(parent, bg=bg_color, **kwargs)
        
        self.command = command
        self.bg_color = bg_color
        self.hover_color = self.adjust_color(bg_color, 20)  # 悬停时变亮
        
        # 创建画布
        self.canvas = tk.Canvas(self, width=width, height=height, bg=bg_color, highlightthickness=0)
        self.canvas.pack()
        
        # 绘制圆角矩形
        self.rect = self.canvas.create_rectangle(0, 0, width, height, fill=bg_color, outline=bg_color, width=0)
        self.text = self.canvas.create_text(width/2, height/2, text=text, fill=fg_color, font=('Microsoft YaHei', 10, 'bold'))
        
        # 绑定事件
        self.canvas.bind("<Enter>", self.on_enter)
        self.canvas.bind("<Leave>", self.on_leave)
        self.canvas.bind("<Button-1>", self.on_click)
        
        # 配置大小
        self.config(width=width, height=height)
        
    def on_enter(self, event):
        """鼠标进入时效果"""
        self.canvas.config(bg=self.hover_color)
        self.canvas.itemconfig(self.rect, fill=self.hover_color, outline=self.hover_color)
        
    def on_leave(self, event):
        """鼠标离开时效果"""
        self.canvas.config(bg=self.bg_color)
        self.canvas.itemconfig(self.rect, fill=self.bg_color, outline=self.bg_color)
        
    def on_click(self, event):
        """点击时效果"""
        self.canvas.itemconfig(self.rect, fill=self.adjust_color(self.bg_color, -20))
        self.canvas.after(100, lambda: self.canvas.itemconfig(self.rect, fill=self.hover_color))
        self.command()
        
    def adjust_color(self, color, delta):
        """调整颜色亮度"""
        if isinstance(color, str) and color.startswith("#"):
            r = int(color[1:3], 16)
            g = int(color[3:5], 16)
            b = int(color[5:7], 16)
            
            r = max(0, min(255, r + delta))
            g = max(0, min(255, g + delta))
            b = max(0, min(255, b + delta))
            
            return f"#{r:02x}{g:02x}{b:02x}"
        return color

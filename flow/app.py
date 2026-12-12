"""启动画面与程序入口。"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import time
from .ui import TodoApp


def show_splash_screen(root):
    """显示启动界面"""
    splash = tk.Toplevel(root)
    splash.title("TaskFlow - 启动中")
    splash.geometry("500x400")
    splash.configure(bg='#f8f9fa')
    
    # 居中显示
    splash.overrideredirect(True)
    screen_width = splash.winfo_screenwidth()
    screen_height = splash.winfo_screenheight()
    x = (screen_width - 500) // 2
    y = (screen_height - 400) // 2
    splash.geometry(f"500x400+{x}+{y}")
    
    # 设置颜色方案
    colors = {
        'primary': '#4361ee',
        'primary_light': '#4895ef',
        'bg_main': '#f8f9fa',
        'bg_card': '#ffffff',
        'text_primary': '#212529',
        'text_secondary': '#6c757d'
    }
    
    # 创建启动界面UI
    main_frame = tk.Frame(splash, bg=colors['bg_main'], 
                         highlightbackground=colors['primary'], 
                         highlightthickness=2)
    main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    # 应用标题和图标
    title_frame = tk.Frame(main_frame, bg=colors['bg_main'])
    title_frame.pack(fill=tk.X, pady=(40, 20))
    
    icon_label = tk.Label(title_frame, text="📋", font=('Arial', 48), 
                         bg=colors['bg_main'], fg=colors['primary'])
    icon_label.pack()
    
    app_name_label = tk.Label(title_frame, text="TaskFlow", 
                             font=('Microsoft YaHei', 24, 'bold'),
                             bg=colors['bg_main'], fg=colors['primary'])
    app_name_label.pack(pady=(10, 5))
    
    subtitle_label = tk.Label(title_frame, text="待办事项管理器", 
                             font=('Microsoft YaHei', 12),
                             bg=colors['bg_main'], fg=colors['text_secondary'])
    subtitle_label.pack()
    
    # 进度条
    progress_frame = tk.Frame(main_frame, bg=colors['bg_main'])
    progress_frame.pack(fill=tk.X, padx=50, pady=(40, 20))
    
    progress = ttk.Progressbar(progress_frame, mode='determinate', length=400, maximum=100)
    progress.pack(fill=tk.X)
    
    progress_label = tk.Label(progress_frame, text="正在初始化应用... 0%",
                             font=('Microsoft YaHei', 9), bg=colors['bg_main'],
                             fg=colors['text_secondary'])
    progress_label.pack(pady=(10, 0))
    
    # status_label = tk.Label(main_frame, text="准备启动...",
                           # font=('Microsoft YaHei', 8), bg=colors['bg_main'],
                           # fg=colors['text_secondary'])
    # status_label.pack(side=tk.BOTTOM, pady=(0, 15))
    
    # 版权信息
    copyright_label = tk.Label(main_frame, 
                              text="© 2026 TaskFlow. All rights reserved.",
                              font=('Microsoft YaHei', 7),
                              bg=colors['bg_main'],
                              fg=colors['text_secondary'])
    copyright_label.pack(side=tk.BOTTOM, pady=(0, 5))
    
    # 更新进度函数
    def update_progress(value, message=""):
        progress['value'] = min(value, 100)
        progress_label.config(text=f"{message} {progress['value']}%")
        splash.update()
    
    def update_status(message):
        status_label.config(text=message)
        splash.update()
    
    # 模拟加载过程
    def simulate_loading():
        loading_steps = [
            (10, "正在初始化应用..."), 
            (25, "正在加载配置文件..."),
            (40, "正在初始化界面..."), 
            (60, "正在加载数据..."),
            (80, "正在启动服务..."), 
            (95, "正在完成启动..."),
            (100, "启动完成!")
        ]
        
        for progress_val, message in loading_steps:
            splash.after(300, update_progress, progress_val, message)
            splash.update()
            time.sleep(0.3)  # 模拟加载延迟
    
    # 开始加载动画
    splash.after(100, simulate_loading)
    return splash
    
def run() -> None:
    """主函数 - 添加托盘支持"""
    root = tk.Tk()
    root.withdraw()  # 先隐藏主窗口
    
    # 显示启动界面
    splash = show_splash_screen(root)
    
    # 全局应用实例
    app_instance = None
    
    def safe_status_update(message):
        """安全更新状态标签"""
        if app_instance and hasattr(app_instance, 'status_label') and app_instance.status_label:
            try:
                app_instance.status_label.config(text=message)
            except Exception as e:
                print(f"更新状态标签失败: {e}")

    def initialize_app():
        nonlocal app_instance
        try:
            # 创建应用实例
            app_instance = TodoApp(root)
            
            # 计算居中位置
            root.update_idletasks()
            width = 1320
            height = 880
            x = (root.winfo_screenwidth() // 2) - (width // 2)
            y = (root.winfo_screenheight() // 2) - (height // 2)
            root.geometry(f'{width}x{height}+{x}+{y}')
            
            # 设置窗口初始为完全透明
            root.attributes('-alpha', 0.0)
            
            # 显示主窗口
            root.deiconify()
            
            def fade_in_window():
                """透明度渐变效果"""
                current_alpha = 0.0
                
                def fade_step():
                    nonlocal current_alpha
                    try:
                        current_alpha += 0.1
                        root.attributes('-alpha', current_alpha)
                        
                        if current_alpha < 1.0:
                            root.after(25, fade_step)
                        else:
                            splash.destroy()
                            root.focus_force()
                            safe_status_update("✅ 应用启动完成")
                    except Exception as e:
                        print(f"渐变效果错误: {e}")
                        try:
                            splash.destroy()
                            root.attributes('-alpha', 1.0)
                            root.focus_force()
                        except:
                            pass
                
                fade_step()
            
            root.after(300, fade_in_window)
            
            return app_instance
            
        except Exception as e:
            try:
                splash.destroy()
            except:
                pass
            root.quit()
            messagebox.showerror("启动错误", f"应用启动失败: {str(e)}")
            return None

    # 延迟初始化
    root.after(2800, initialize_app)
    
    root.mainloop()

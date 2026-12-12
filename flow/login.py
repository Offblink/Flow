"""登录 / 注册窗口。"""

import tkinter as tk


class LoginDialog:
    """登录注册对话框"""
    
    def __init__(self, parent, user_manager, on_success_callback):
        self.parent = parent
        self.user_manager = user_manager
        self.on_success_callback = on_success_callback
        
        # 设置颜色
        self.colors = {
            'primary': '#4361ee',
            'primary_light': '#4895ef',
            'success': '#4cc9f0',
            'danger': '#e63946',
            'bg_main': '#f8f9fa',
            'bg_card': '#ffffff',
            'text_dark': '#212529',
            'text_gray': '#6c757d',
            
            # 添加缺失的颜色定义
            'gray_light': '#e9ecef',  # 添加这一行
            'gray': '#adb5bd',       # 添加这一行
            'gray_dark': '#495057'   # 添加这一行
        }
        
        # 创建对话框
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("用户登录 - TaskFlow")
        self.dialog.configure(bg='#f8f9fa')
        self.dialog.resizable(False, False)
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        # 先计算并设置窗口位置，再设置大小（效仿统计窗口）
        self.center_window()
        
        # 创建界面
        self.setup_ui()
        
        # 确保窗口正确显示
        self.dialog.update_idletasks()
    
    def center_window(self):
        """窗口居中显示 - 修复版本"""
        # 设置窗口大小
        width = 400
        height = 520
        
        # 计算居中位置
        screen_width = self.dialog.winfo_screenwidth()
        screen_height = self.dialog.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        
        # 一次性设置几何属性（效仿统计窗口）
        self.dialog.geometry(f"{width}x{height}+{x}+{y}")
    
    def setup_ui(self):
        """设置登录注册界面"""
        # 主容器
        main_frame = tk.Frame(self.dialog, bg=self.colors['bg_main'])
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # 应用标题
        title_frame = tk.Frame(main_frame, bg=self.colors['bg_main'])
        title_frame.pack(fill=tk.X, pady=(0, 30))
        
        title_label = tk.Label(title_frame,
                              text="🔐 TaskFlow",
                              font=('Microsoft YaHei', 24, 'bold'),
                              bg=self.colors['bg_main'],
                              fg=self.colors['primary'])
        title_label.pack()
        
        subtitle_label = tk.Label(title_frame,
                                 text="请登录或注册以继续",
                                 font=('Microsoft YaHei', 12),
                                 bg=self.colors['bg_main'],
                                 fg=self.colors['text_gray'])
        subtitle_label.pack(pady=(5, 0))
        
        # 登录注册卡片
        card_frame = tk.Frame(main_frame, bg=self.colors['bg_card'], relief=tk.RAISED, bd=1)
        card_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
        # 选项卡
        self.tab_var = tk.StringVar(value="login")
        
        # 选项卡按钮框架
        tab_frame = tk.Frame(card_frame, bg=self.colors['bg_card'])
        tab_frame.pack(fill=tk.X, padx=20, pady=20)
        
        login_tab = tk.Radiobutton(tab_frame,
                                  text="登录",
                                  variable=self.tab_var,
                                  value="login",
                                  command=self.switch_tab,
                                  font=('Microsoft YaHei', 12, 'bold'),
                                  bg=self.colors['bg_card'],
                                  fg=self.colors['text_dark'],
                                  selectcolor=self.colors['bg_card'],
                                  cursor="hand2")
        login_tab.pack(side=tk.LEFT)
        
        register_tab = tk.Radiobutton(tab_frame,
                                     text="注册",
                                     variable=self.tab_var,
                                     value="register",
                                     command=self.switch_tab,
                                     font=('Microsoft YaHei', 12, 'bold'),
                                     bg=self.colors['bg_card'],
                                     fg=self.colors['text_dark'],
                                     selectcolor=self.colors['bg_card'],
                                     cursor="hand2")
        register_tab.pack(side=tk.LEFT, padx=(20, 0))
        
        # 为选项卡添加悬停效果
        self.setup_tab_hover(login_tab)
        self.setup_tab_hover(register_tab)
        
        # 内容区域
        self.content_frame = tk.Frame(card_frame, bg=self.colors['bg_card'])
        self.content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))
        
        # 状态标签
        self.status_label = tk.Label(card_frame,
                                    text="",
                                    font=('Microsoft YaHei', 10),
                                    bg=self.colors['bg_card'],
                                    fg=self.colors['danger'])
        self.status_label.pack(pady=(0, 10))
        
        # 初始显示登录界面
        self.show_login_form()
        
    def setup_tab_hover(self, radio_button):
        """为选项卡设置悬停效果"""
        original_bg = radio_button.cget('bg')
        original_fg = radio_button.cget('fg')
        
        def on_enter(event):
            if radio_button.cget('state') != 'disabled':
                radio_button.configure(bg=self.colors['gray_light'], fg=self.colors['primary'])
        
        def on_leave(event):
            if radio_button.cget('state') != 'disabled':
                radio_button.configure(bg=original_bg, fg=original_fg)
        
        radio_button.bind("<Enter>", on_enter)
        radio_button.bind("<Leave>", on_leave)
        
    def switch_tab(self):
        """切换选项卡"""
        # 清空状态信息
        self.status_label.config(text="")
        
        # 清空内容区域
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        
        # 显示对应表单
        if self.tab_var.get() == "login":
            self.show_login_form()
        else:
            self.show_register_form()
    
    def show_login_form(self):
        """显示登录表单"""
        # 用户名
        username_label = tk.Label(self.content_frame,
                                 text="用户名:",
                                 font=('Microsoft YaHei', 11),
                                 bg=self.colors['bg_card'],
                                 fg=self.colors['text_dark'])
        username_label.pack(anchor=tk.W, pady=(0, 5))
        
        self.login_username = tk.Entry(self.content_frame,
                                      font=('Microsoft YaHei', 11),
                                      bg='#ffffff',
                                      relief=tk.FLAT,
                                      highlightthickness=1,
                                      highlightcolor=self.colors['primary'])
        self.login_username.pack(fill=tk.X, pady=(0, 15))
        self.login_username.focus()
        
        # 密码
        password_label = tk.Label(self.content_frame,
                                 text="密码:",
                                 font=('Microsoft YaHei', 11),
                                 bg=self.colors['bg_card'],
                                 fg=self.colors['text_dark'])
        password_label.pack(anchor=tk.W, pady=(0, 5))
        
        self.login_password = tk.Entry(self.content_frame,
                                      font=('Microsoft YaHei', 11),
                                      show="*",
                                      bg='#ffffff',
                                      relief=tk.FLAT,
                                      highlightthickness=1,
                                      highlightcolor=self.colors['primary'])
        self.login_password.pack(fill=tk.X, pady=(0, 20))
        
        # 绑定回车键
        self.login_password.bind('<Return>', lambda e: self.do_login())
        
        # 记住登录复选框
        self.remember_var = tk.BooleanVar(value=False)
        
        remember_frame = tk.Frame(self.content_frame, bg=self.colors['bg_card'])
        remember_frame.pack(fill=tk.X, pady=(10, 20))
        
        # 自定义复选框
        self.remember_check = tk.Checkbutton(
            remember_frame,
            text="记住登录",
            variable=self.remember_var,
            font=('Microsoft YaHei', 10),
            bg=self.colors['bg_card'],
            fg=self.colors['text_dark'],
            selectcolor=self.colors['bg_card'],
            activebackground=self.colors['bg_card'],
            activeforeground=self.colors['primary'],
            cursor="hand2"
        )
        self.remember_check.pack(side=tk.LEFT)
        
        # 为复选框添加悬停效果
        self.setup_checkbutton_hover(self.remember_check)
        
        # 检查是否有记住的用户
        remembered_username, _ = self.user_manager.get_remembered_user()
        if remembered_username:
            self.login_username.insert(0, remembered_username)
            self.remember_var.set(True)
        
    def setup_checkbutton_hover(self, checkbutton):
        """为复选框设置悬停效果"""
        original_bg = checkbutton.cget('bg')
        original_fg = checkbutton.cget('fg')
        
        def on_enter(event):
            checkbutton.configure(bg=self.colors['gray_light'], fg=self.colors['primary'])
        
        def on_leave(event):
            checkbutton.configure(bg=original_bg, fg=original_fg)
        
        checkbutton.bind("<Enter>", on_enter)
        checkbutton.bind("<Leave>", on_leave)
    
    def show_register_form(self):
        """显示注册表单"""
        # 用户名
        username_label = tk.Label(self.content_frame,
                                 text="用户名:",
                                 font=('Microsoft YaHei', 11),
                                 bg=self.colors['bg_card'],
                                 fg=self.colors['text_dark'])
        username_label.pack(anchor=tk.W, pady=(0, 5))
        
        self.register_username = tk.Entry(self.content_frame,
                                         font=('Microsoft YaHei', 11),
                                         bg='#ffffff',
                                         relief=tk.FLAT,
                                         highlightthickness=1,
                                         highlightcolor=self.colors['primary'])
        self.register_username.pack(fill=tk.X, pady=(0, 15))
        self.register_username.focus()
        
        # 密码
        password_label = tk.Label(self.content_frame,
                                 text="密码:",
                                 font=('Microsoft YaHei', 11),
                                 bg=self.colors['bg_card'],
                                 fg=self.colors['text_dark'])
        password_label.pack(anchor=tk.W, pady=(0, 5))
        
        self.register_password = tk.Entry(self.content_frame,
                                         font=('Microsoft YaHei', 11),
                                         show="*",
                                         bg='#ffffff',
                                         relief=tk.FLAT,
                                         highlightthickness=1,
                                         highlightcolor=self.colors['primary'])
        self.register_password.pack(fill=tk.X, pady=(0, 15))
        
        # 确认密码
        confirm_label = tk.Label(self.content_frame,
                                text="确认密码:",
                                font=('Microsoft YaHei', 11),
                                bg=self.colors['bg_card'],
                                fg=self.colors['text_dark'])
        confirm_label.pack(anchor=tk.W, pady=(0, 5))
        
        self.register_confirm = tk.Entry(self.content_frame,
                                         font=('Microsoft YaHei', 11),
                                         show="*",
                                         bg='#ffffff',
                                         relief=tk.FLAT,
                                         highlightthickness=1,
                                         highlightcolor=self.colors['primary'])
        self.register_confirm.pack(fill=tk.X, pady=(0, 20))
        
        # 绑定回车键
        self.register_confirm.bind('<Return>', lambda e: self.do_register())
        
    def do_login(self):
        """执行登录操作 - 添加记住登录功能"""
        username = self.login_username.get().strip()
        password = self.login_password.get().strip()
        
        if not username or not password:
            self.status_label.config(text="请输入用户名和密码")
            return
        
        success, message = self.user_manager.login(username, password)
        
        if success:
            # 如果勾选了记住登录，保存用户信息
            if self.remember_var.get():
                self.user_manager.remember_user(username, password)
            else:
                # 如果没有勾选，清除之前记住的信息
                self.user_manager.forget_user()
            
            self.status_label.config(text=message, fg=self.colors['success'])
            self.dialog.after(1000, self.on_success)
        else:
            self.status_label.config(text=message, fg=self.colors['danger'])
    
    def do_register(self):
        """执行注册操作"""
        username = self.register_username.get().strip()
        password = self.register_password.get().strip()
        confirm = self.register_confirm.get().strip()
        
        if not username or not password or not confirm:
            self.status_label.config(text="请填写所有字段")
            return
        
        if password != confirm:
            self.status_label.config(text="两次输入的密码不一致")
            return
        
        success, message = self.user_manager.register(username, password)
        
        if success:
            self.status_label.config(text=message, fg=self.colors['success'])
            # 注册成功后自动切换到登录标签页
            self.dialog.after(1000, lambda: self.tab_var.set("login"))
            self.dialog.after(1200, self.switch_tab)
        else:
            self.status_label.config(text=message, fg=self.colors['danger'])
    
    def on_success(self):
        """登录成功后的回调"""
        self.dialog.destroy()
        self.on_success_callback()

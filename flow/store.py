"""用户与配置：注册、登录、记住我，全部落 JSON。"""

from datetime import datetime, timedelta
import json
import os
import hashlib
from typing import List, Dict, Optional, Tuple


class UserManager:
    """用户管理类"""
    
    def __init__(self):
        self.users_file = "users.json"
        self.current_user = None
        self.users = {}
        self.load_users()
        self.config_file = "app_config.json"
        self.load_config()
        
    def load_config(self):
        """加载应用配置"""
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    self.config = json.load(f)
            except:
                self.config = {}
        else:
            self.config = {}
    
    def save_config(self):

        """保存应用配置"""
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"保存配置失败: {e}")
            return False
   
    def remember_user(self, username, password):
        """记住用户登录信息"""
        # 对密码进行简单加密（实际应用中应该使用更安全的加密方式）
        import base64
        encoded_password = base64.b64encode(password.encode()).decode()
        self.config['remembered_user'] = {
            'username': username,
            'password': encoded_password,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        self.save_config()
    
    def auto_login(self):
        """尝试自动登录"""
        username, password = self.get_remembered_user()
        if username and password:
            return self.login(username, password)
        return False, "无记住的登录信息"
    
    def load_users(self):
        """加载用户数据"""
        if os.path.exists(self.users_file):
            try:
                with open(self.users_file, 'r', encoding='utf-8') as f:
                    self.users = json.load(f)
            except:
                self.users = {}
    
    def save_users(self):
        """保存用户数据"""
        try:
            with open(self.users_file, 'w', encoding='utf-8') as f:
                json.dump(self.users, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"保存用户数据失败: {e}")
            return False
    
    def hash_password(self, password: str) -> str:
        """密码哈希处理"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def register(self, username: str, password: str) -> tuple:
        """用户注册"""
        if not username or not password:
            return False, "用户名和密码不能为空"
        
        if len(username) < 3:
            return False, "用户名至少需要3个字符"
        
        if len(password) < 6:
            return False, "密码至少需要6个字符"
        
        if username in self.users:
            return False, "用户名已存在"
        
        # 创建用户数据
        self.users[username] = {
            'password': self.hash_password(password),
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'last_login': None
        }
        
        if self.save_users():
            return True, "注册成功"
        else:
            return False, "注册失败，请重试"
    
    def login(self, username: str, password: str) -> tuple:
        """用户登录"""
        if not username or not password:
            return False, "用户名和密码不能为空"
        
        if username not in self.users:
            return False, "用户名不存在"
        
        if self.users[username]['password'] != self.hash_password(password):
            return False, "密码错误"
        
        # 更新最后登录时间
        self.users[username]['last_login'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        self.save_users()
        
        self.current_user = username
        return True, "登录成功"
    
    def logout(self):
        """用户登出"""
        self.current_user = None
    
    def is_logged_in(self) -> bool:
        """检查是否已登录"""
        return self.current_user is not None
    
    def get_current_user(self) -> Optional[str]:
        """获取当前用户"""
        return self.current_user
    
    def get_user_data_file(self) -> str:
        """获取当前用户的数据文件路径"""
        if self.current_user:
            return f"todo_data_{self.current_user}.json"
        return "todo_data.json"
        
    def forget_user(self):
        """忘记用户登录信息"""
        if 'remembered_user' in self.config:
            del self.config['remembered_user']
            self.save_config()
    
    def get_remembered_user(self):
        """获取记住的用户信息"""
        if 'remembered_user' in self.config:
            remembered = self.config['remembered_user']
            # 检查是否在7天内（可调整）
            try:
                timestamp = datetime.strptime(remembered['timestamp'], '%Y-%m-%d %H:%M:%S')
                if (datetime.now() - timestamp).days <= 7:  # 7天内有效
                    import base64
                    password = base64.b64decode(remembered['password'].encode()).decode()
                    return remembered['username'], password
            except:
                pass
        return None, None

"""TodoItem —— 一条待办，带序列化与时间描述。"""

from datetime import datetime, timedelta
from typing import List, Dict, Optional, Tuple


class TodoItem:
    """待办事项项类"""
    def __init__(self, id: int, note: str, date_type: str, 
                 date1: Optional[datetime] = None, date2: Optional[datetime] = None):
        self.id = id
        self.note = note
        self.date_type = date_type  # "instant"、"long" 或 "timeless"
        self.date1 = date1  # 对于即时事项是时间点，对于长期事项是开始时间，无时限任务为None
        self.date2 = date2  # 仅对长期事项有效，是结束时间
        self.completed = False
        self.completed_date = None
        self.created_date = datetime.now()
    
    def to_dict(self) -> Dict:
        """将事项转换为字典格式以便保存"""
        return {
            'id': self.id,
            'note': self.note,
            'date_type': self.date_type,
            'date1': self.date1.strftime('%Y-%m-%d %H:%M') if self.date1 else None,
            'date2': self.date2.strftime('%Y-%m-%d %H:%M') if self.date2 else None,
            'completed': self.completed,
            'completed_date': self.completed_date.strftime('%Y-%m-%d %H:%M') if self.completed_date else None,
            'created_date': self.created_date.strftime('%Y-%m-%d %H:%M')
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'TodoItem':
        """从字典创建事项"""
        item = cls(
            id=data['id'],
            note=data['note'],
            date_type=data['date_type']
        )
        
        if data['date1']:
            item.date1 = datetime.strptime(data['date1'], '%Y-%m-%d %H:%M')
        
        if data['date2']:
            item.date2 = datetime.strptime(data['date2'], '%Y-%m-%d %H:%M')
        
        item.completed = data['completed']
        if data['completed_date']:
            item.completed_date = datetime.strptime(data['completed_date'], '%Y-%m-%d %H:%M')
        
        item.created_date = datetime.strptime(data['created_date'], '%Y-%m-%d %H:%M')
        return item
            
    def get_time_info(self) -> Tuple[str, str, str]:
        """
        获取时间信息
        返回: (显示日期, 星期几, 状态信息)
        """
        now = datetime.now()
        
        if self.completed and self.completed_date:
            # 已完成事项的时间显示逻辑
            if self.date_type == "instant":
                due_date = self.date1
                time_diff = self.completed_date - due_date
                total_seconds = time_diff.total_seconds()
                
                # 判断是否准时完成（前后6小时内）
                if abs(total_seconds) <= 6 * 3600:  # 6小时内的完成视为准时
                    if total_seconds < 0:
                        status = "准时完成（提前）"
                    else:
                        status = "准时完成"
                    # 但卡片显示保持原有逻辑
                    if total_seconds < 0:
                        total_seconds = abs(total_seconds)
                        if total_seconds < 3600:
                            minutes = int(total_seconds // 60)
                            status = f"超前完成 {minutes} 分钟"
                        elif total_seconds < 86400:
                            hours = int(total_seconds // 3600)
                            status = f"超前完成 {hours} 小时"
                        else:
                            days = time_diff.days
                            status = f"超前完成 {-days} 天"
                    else:
                        if total_seconds < 3600:
                            minutes = int(total_seconds // 60)
                            status = f"延后完成 {minutes} 分钟"
                        elif total_seconds < 86400:
                            hours = int(total_seconds // 3600)
                            status = f"延后完成 {hours} 小时"
                        else:
                            days = time_diff.days
                            status = f"延后完成 {days} 天"
                else:
                    # 原有逻辑保持不变
                    if total_seconds < 0:
                        total_seconds = abs(total_seconds)
                        if total_seconds < 3600:
                            minutes = int(total_seconds // 60)
                            status = f"超前完成 {minutes} 分钟"
                        elif total_seconds < 86400:
                            hours = int(total_seconds // 3600)
                            status = f"超前完成 {hours} 小时"
                        else:
                            days = time_diff.days
                            status = f"超前完成 {-days} 天"
                    else:
                        if total_seconds < 3600:
                            minutes = int(total_seconds // 60)
                            status = f"延后完成 {minutes} 分钟"
                        elif total_seconds < 86400:
                            hours = int(total_seconds // 3600)
                            status = f"延后完成 {hours} 小时"
                        else:
                            days = time_diff.days
                            status = f"延后完成 {days} 天"
                
                date_str = self.date1.strftime('%Y-%m-%d %H:%M')
                week_day = self.completed_date.strftime('%A')
                
            elif self.date_type == "long":
                due_date = self.date2
                time_diff = self.completed_date - due_date
                total_seconds = time_diff.total_seconds()
                
                # 判断是否准时完成（前后6小时内）
                if abs(total_seconds) <= 6 * 3600:
                    if total_seconds < 0:
                        status = "准时完成（提前）"
                    else:
                        status = "准时完成"
                    # 但卡片显示保持原有逻辑
                    if total_seconds < 0:
                        total_seconds = abs(total_seconds)
                        if total_seconds < 3600:
                            minutes = int(total_seconds // 60)
                            status = f"超前完成 {minutes} 分钟"
                        elif total_seconds < 86400:
                            hours = int(total_seconds // 3600)
                            status = f"超前完成 {hours} 小时"
                        else:
                            days = time_diff.days
                            status = f"超前完成 {-days} 天"
                    else:
                        if total_seconds < 3600:
                            minutes = int(total_seconds // 60)
                            status = f"延后完成 {minutes} 分钟"
                        elif total_seconds < 86400:
                            hours = int(total_seconds // 3600)
                            status = f"延后完成 {hours} 小时"
                        else:
                            days = time_diff.days
                            status = f"延后完成 {days} 天"
                else:
                    # 原有逻辑保持不变
                    if total_seconds < 0:
                        total_seconds = abs(total_seconds)
                        if total_seconds < 3600:
                            minutes = int(total_seconds // 60)
                            status = f"超前完成 {minutes} 分钟"
                        elif total_seconds < 86400:
                            hours = int(total_seconds // 3600)
                            status = f"超前完成 {hours} 小时"
                        else:
                            days = time_diff.days
                            status = f"超前完成 {-days} 天"
                    else:
                        if total_seconds < 3600:
                            minutes = int(total_seconds // 60)
                            status = f"延后完成 {minutes} 分钟"
                        elif total_seconds < 86400:
                            hours = int(total_seconds // 3600)
                            status = f"延后完成 {hours} 小时"
                        else:
                            days = time_diff.days
                            status = f"延后完成 {days} 天"
                
                date_str = f"{self.date1.strftime('%Y-%m-%d')} 至 {self.date2.strftime('%Y-%m-%d')}"
                week_day = self.completed_date.strftime('%A')
                
            else:  # timeless
                date_str = "无时限"
                week_day = self.completed_date.strftime('%A')
                status = f"完成于 {self.completed_date.strftime('%Y-%m-%d %H:%M')}"
            
            return date_str, week_day, status
        
        # 未完成事项的逻辑保持不变...
        # [原有的未完成事项逻辑]
        
        # 未完成事项 - 这是需要修改的部分
        if self.date_type == "instant":
            date_str = self.date1.strftime('%Y-%m-%d %H:%M')
            week_day = self.date1.strftime('%A')
            
            if now < self.date1:
                # 距离开始时间
                time_diff = self.date1 - now
                total_seconds = time_diff.total_seconds()
                
                if total_seconds < 3600:  # 小于1小时
                    minutes = int(total_seconds // 60)
                    status = f"距离截止还有 {minutes} 分钟"
                elif total_seconds < 86400:  # 小于1天
                    hours = int(total_seconds // 3600)
                    status = f"距离截止还有 {hours} 小时"
                else:
                    days = time_diff.days
                    status = f"距离截止还有 {days} 天"
            elif now > self.date1:
                # 已逾期时间
                time_diff = now - self.date1
                total_seconds = time_diff.total_seconds()
                
                if total_seconds < 3600:  # 小于1小时
                    minutes = int(total_seconds // 60)
                    status = f"已逾期 {minutes} 分钟"
                elif total_seconds < 86400:  # 小于1天
                    hours = int(total_seconds // 3600)
                    status = f"已逾期 {hours} 小时"
                else:
                    days = time_diff.days
                    status = f"已逾期 {days} 天"
            else:
                status = "今天到期"
            return date_str, week_day, status
        
        elif self.date_type == "long":
            date_str = f"{self.date1.strftime('%Y-%m-%d')} 至 {self.date2.strftime('%Y-%m-%d')}"
            week_day = self.date1.strftime('%A')
            
            if now < self.date1:
                # 距离开始时间
                time_diff = self.date1 - now
                total_seconds = time_diff.total_seconds()
                
                if total_seconds < 3600:  # 小于1小时
                    minutes = int(total_seconds // 60)
                    status = f"距离开始还有 {minutes} 分钟"
                elif total_seconds < 86400:  # 小于1天
                    hours = int(total_seconds // 3600)
                    status = f"距离开始还有 {hours} 小时"
                else:
                    days = time_diff.days
                    status = f"距离开始还有 {days} 天"
            elif self.date1 <= now <= self.date2:
                # 距离结束时间
                time_diff = self.date2 - now
                total_seconds = time_diff.total_seconds()
                
                if total_seconds < 3600:  # 小于1小时
                    minutes = int(total_seconds // 60)
                    status = f"距离结束还有 {minutes} 分钟"
                elif total_seconds < 86400:  # 小于1天
                    hours = int(total_seconds // 3600)
                    status = f"距离结束还有 {hours} 小时"
                else:
                    days = time_diff.days
                    status = f"距离结束还有 {days} 天"
            else:  # now > self.date2
                # 已逾期时间
                time_diff = now - self.date2
                total_seconds = time_diff.total_seconds()
                
                if total_seconds < 3600:  # 小于1小时
                    minutes = int(total_seconds // 60)
                    status = f"已逾期 {minutes} 分钟"
                elif total_seconds < 86400:  # 小于1天
                    hours = int(total_seconds // 3600)
                    status = f"已逾期 {hours} 小时"
                else:
                    days = time_diff.days
                    status = f"已逾期 {days} 天"
            return date_str, week_day, status
        
        else:  # timeless
            date_str = "无时限"
            week_day = "随时"
            status = "无时间限制"
            return date_str, week_day, status

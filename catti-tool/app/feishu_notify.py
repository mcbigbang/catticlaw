"""
飞书通知模块
负责定时提醒消息的发送
"""

import logging
from pathlib import Path
import sys

logger = logging.getLogger(__name__)

# 尝试导入飞书相关模块
try:
    # 检查是否有飞书扩展
    from openclaw.extensions.feishu import FeishuPlugin
    HAS_FEISHU = True
except ImportError:
    HAS_FEISHU = False


class FeishuNotifier:
    """
    飞书通知器
    用于发送每日练习提醒到飞书
    """

    def __init__(self):
        self.enabled = HAS_FEISHU
        if not self.enabled:
            logger.warning("飞书扩展未安装，提醒功能不可用")

    def send_reminder(self, message: str):
        """
        发送提醒消息

        通过OpenClaw的飞书channel发送消息

        Args:
            message: 提醒文本内容
        """
        if not self.enabled:
            logger.info(f"[模拟发送] {message}")
            return

        try:
            # 通过OpenClaw发送消息
            # 这里需要根据OpenClaw的实际API进行调整
            self._send_via_openclaw(message)
        except Exception as e:
            logger.error(f"发送飞书消息失败: {e}")

    def _send_via_openclaw(self, message: str):
        """
        通过OpenClaw发送消息
        """
        # TODO: 实现通过OpenClaw发送消息的具体逻辑
        # 需要使用sessions_send或其他API
        logger.info(f"[OpenClaw发送] {message[:50]}...")


# 全局通知器实例
notifier = FeishuNotifier()


def get_notify_callback():
    """
    获取通知回调函数
    用于调度器调用
    """
    return notifier.send_reminder

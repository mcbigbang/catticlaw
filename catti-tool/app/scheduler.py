"""
每日定时提醒模块
使用APScheduler进行定时任务调度
"""

from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

# 全局调度器实例
scheduler = BackgroundScheduler()

def init_scheduler(notify_callback):
    """
    初始化定时调度器

    Args:
        notify_callback: 回调函数，用于发送飞书通知
    """
    # 每天早上8点执行
    scheduler.add_job(
        func=daily_reminder,
        trigger=CronTrigger(hour=8, minute=0, timezone='Asia/Shanghai'),
        args=[notify_callback],
        id='daily_reminder',
        name='每日练习提醒',
        replace_existing=True
    )

    # 检查连续学习状态（下午6点）
    scheduler.add_job(
        func=check_streak,
        trigger=CronTrigger(hour=18, minute=0, timezone='Asia/Shanghai'),
        args=[notify_callback],
        id='check_streak',
        name='检查学习连续性',
        replace_existing=True
    )

    scheduler.start()
    logger.info("定时调度器已启动")


def daily_reminder(notify_callback):
    """
    每日练习提醒
    """
    from .database import get_today_practice, get_user_settings

    today = datetime.now().strftime('%Y年%m月%d日')
    settings = get_user_settings()

    if not settings or not settings.get('remind_enabled', True):
        return

    practice = get_today_practice()

    if not practice:
        message = f"""
🌅 早安！新的一天开始了

📅 今日是{today}

📝 今日任务：
• 🇬🇧 英译汉练习
• 🇨🇳 汉译英练习

⏰ 建议安排：
上午完成英译汉（60分钟）
下午完成汉译英（60分钟）

💪 坚持学习，向着目标前进！
"""
    else:
        ec_done = practice.get('ec_completed', False)
        ce_done = practice.get('ce_completed', False)

        if ec_done and ce_done:
            message = f"""
🌅 早安！{today}

✅ 昨日任务已全部完成！

📊 今日继续加油！
• 🇬🇧 英译汉
• 🇨🇳 汉译英

🔥 连续学习第{settings.get('streak_days', 0) + 1}天
"""
        elif ec_done:
            message = f"""
🌅 早安！{today}

📝 今日任务：
• 🇨🇳 汉译英（英译汉已完成✓）

💡 小提示：每天进步一点点！
"""
        elif ce_done:
            message = f"""
🌅 早安！{today}

📝 今日任务：
• 🇬🇧 英译汉（汉译英已完成✓）

💡 小提示：每天进步一点点！
"""
        else:
            streak = settings.get('streak_days', 0)
            message = f"""
🌅 早安！{today}

📝 今日任务：
• 🇬🇧 英译汉练习
• 🇨🇳 汉译英练习

🔥 连续学习：{streak}天

⏰ 记得每天坚持哦！
"""

    try:
        notify_callback(message)
        logger.info("每日提醒已发送")
    except Exception as e:
        logger.error(f"发送提醒失败: {e}")


def check_streak(notify_callback):
    """
    检查学习连续性，连续学习中断前发送鼓励
    """
    from .database import get_user_settings

    settings = get_user_settings()
    if not settings:
        return

    streak = settings.get('streak_days', 0)
    last_date = settings.get('last_practice_date')

    today = datetime.now().date()

    # 如果今天还没练习
    if last_date != today.isoformat():
        message = f"""
🌆 下午好！

📋 今日练习还没开始哦

• 🇬🇧 英译汉
• 🇨🇳 汉译英

🔥 你的连续学习记录：{streak}天

⏰ 今晚之前完成还能保持记录！
"""

        try:
            notify_callback(message)
        except Exception as e:
            logger.error(f"发送鼓励失败: {e}")


def stop_scheduler():
    """停止调度器"""
    if scheduler.running:
        scheduler.shutdown()
        logger.info("定时调度器已停止")

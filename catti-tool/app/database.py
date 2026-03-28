"""
CATTI二级笔译备考工具 - 数据库模块
SQLite轻量级存储
"""

import sqlite3
from datetime import datetime, timedelta
from pathlib import Path
from contextlib import contextmanager
import json

DB_PATH = Path(__file__).parent.parent / "data" / "catti_questions.db"

def get_db():
    """获取数据库连接"""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

@contextmanager
def db_cursor():
    """数据库上下文管理器"""
    conn = get_db()
    try:
        cursor = conn.cursor()
        yield cursor
        conn.commit()
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()

def init_db():
    """初始化数据库表结构"""
    with db_cursor() as cursor:
        # 每日练习记录
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS daily_practice (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                practice_date DATE NOT NULL UNIQUE,
                ec_text TEXT,           -- 英译汉原文
                ec_source TEXT,          -- 来源
                ec_source_url TEXT,      -- 来源链接
                ce_text TEXT,           -- 汉译英原文
                ce_source TEXT,          -- 来源
                ce_source_url TEXT,      -- 来源链接
                ec_completed BOOLEAN DEFAULT 0,
                ce_completed BOOLEAN DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # 提交记录
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS submission (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                practice_id INTEGER NOT NULL,
                direction TEXT NOT NULL,  -- 'ec' or 'ce'
                user_translation TEXT NOT NULL,
                total_score REAL,
                accuracy_score REAL,
                fluency_score REAL,
                logic_score REAL,
                format_score REAL,
                optimized_translation TEXT,
                error_log TEXT,           -- JSON存储错误列表
                submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (practice_id) REFERENCES daily_practice(id)
            )
        """)

        # 生词本
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS vocab_book (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                word TEXT NOT NULL,
                definition TEXT,
                example TEXT,
                notes TEXT,
                added_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # 每周模拟考
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS weekly_mock (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                week_start DATE NOT NULL,
                ec1_text TEXT,
                ec2_text TEXT,
                ce1_text TEXT,
                ce2_text TEXT,
                ec1_submitted BOOLEAN DEFAULT 0,
                ec2_submitted BOOLEAN DEFAULT 0,
                ce1_submitted BOOLEAN DEFAULT 0,
                ce2_submitted BOOLEAN DEFAULT 0,
                total_score REAL,
                completed_at TIMESTAMP,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # 模拟考提交
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS mock_submission (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                mock_id INTEGER NOT NULL,
                direction TEXT NOT NULL,
                user_translation TEXT NOT NULL,
                total_score REAL,
                error_log TEXT,
                submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (mock_id) REFERENCES weekly_mock(id)
            )
        """)

        # 用户设置
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS user_settings (
                id INTEGER PRIMARY KEY,
                reminder_time TEXT DEFAULT '08:00',
                remind_enabled BOOLEAN DEFAULT 1,
                streak_days INTEGER DEFAULT 0,
                last_practice_date DATE,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # 初始化用户设置（如果不存在）
        cursor.execute("SELECT COUNT(*) FROM user_settings")
        if cursor.fetchone()[0] == 0:
            cursor.execute("INSERT INTO user_settings (id) VALUES (1)")

# ============ 每日练习操作 ============

def get_today_practice():
    """获取今日练习"""
    today = datetime.now().date().isoformat()
    with db_cursor() as cursor:
        cursor.execute(
            "SELECT * FROM daily_practice WHERE practice_date = ?",
            (today,)
        )
        row = cursor.fetchone()
        return dict(row) if row else None

def create_daily_practice(ec_text, ec_source, ec_source_url, ce_text, ce_source, ce_source_url):
    """创建今日练习"""
    today = datetime.now().date().isoformat()
    with db_cursor() as cursor:
        cursor.execute("""
            INSERT OR REPLACE INTO daily_practice 
            (practice_date, ec_text, ec_source, ec_source_url, ce_text, ce_source, ce_source_url)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (today, ec_text, ec_source, ec_source_url, ce_text, ce_source, ce_source_url))
        return cursor.lastrowid

def save_submission(practice_id, direction, user_translation, scores, optimized, error_log):
    """保存提交记录"""
    with db_cursor() as cursor:
        # 更新练习完成状态
        field = "ec_completed" if direction == "ec" else "ce_completed"
        cursor.execute(f"""
            UPDATE daily_practice SET {field} = 1 WHERE id = ?
        """, (practice_id,))

        # 插入提交记录
        cursor.execute("""
            INSERT INTO submission 
            (practice_id, direction, user_translation, total_score,
             accuracy_score, fluency_score, logic_score, format_score,
             optimized_translation, error_log)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            practice_id, direction, user_translation,
            scores['total'], scores['accuracy'], scores['fluency'],
            scores['logic'], scores['format'],
            optimized, json.dumps(error_log, ensure_ascii=False)
        ))
        return cursor.lastrowid

def get_submissions_by_practice(practice_id):
    """获取某日练习的所有提交"""
    with db_cursor() as cursor:
        cursor.execute(
            "SELECT * FROM submission WHERE practice_id = ? ORDER BY submitted_at",
            (practice_id,)
        )
        return [dict(row) for row in cursor.fetchall()]

def get_recent_submissions(days=7):
    """获取最近N天的提交记录"""
    since = (datetime.now() - timedelta(days=days)).date().isoformat()
    with db_cursor() as cursor:
        cursor.execute("""
            SELECT s.*, p.practice_date 
            FROM submission s
            JOIN daily_practice p ON s.practice_id = p.id
            WHERE p.practice_date >= ?
            ORDER BY p.practice_date DESC, s.submitted_at DESC
        """, (since,))
        return [dict(row) for row in cursor.fetchall()]

# ============ 词汇操作 ============

def get_daily_vocab():
    """获取今日词汇（随机10个）"""
    with db_cursor() as cursor:
        cursor.execute("""
            SELECT * FROM vocab_book 
            ORDER BY RANDOM() LIMIT 10
        """)
        return [dict(row) for row in cursor.fetchall()]

def add_vocab(word, definition, example, notes=""):
    """添加词汇到生词本"""
    with db_cursor() as cursor:
        cursor.execute("""
            INSERT INTO vocab_book (word, definition, example, notes)
            VALUES (?, ?, ?, ?)
        """, (word, definition, example, notes))
        return cursor.lastrowid

def get_vocab_book():
    """获取完整生词本"""
    with db_cursor() as cursor:
        cursor.execute("SELECT * FROM vocab_book ORDER BY added_at DESC")
        return [dict(row) for row in cursor.fetchall()]

# ============ 报告统计 ============

def get_error_stats(days=7):
    """获取错误类型统计"""
    submissions = get_recent_submissions(days)
    stats = {
        '长难句': 0,
        '中式表达': 0,
        '用词术语': 0,
        '逻辑混乱': 0
    }
    for sub in submissions:
        if sub['error_log']:
            errors = json.loads(sub['error_log'])
            for err in errors:
                cat = err.get('category', '')
                if cat in stats:
                    stats[cat] += 1
    return stats

def get_weekly_mock(week_start):
    """获取指定周的模拟考"""
    with db_cursor() as cursor:
        cursor.execute(
            "SELECT * FROM weekly_mock WHERE week_start = ?",
            (week_start,)
        )
        row = cursor.fetchone()
        return dict(row) if row else None

def create_weekly_mock(week_start, ec1, ec2, ce1, ce2):
    """创建模拟考"""
    with db_cursor() as cursor:
        cursor.execute("""
            INSERT OR REPLACE INTO weekly_mock
            (week_start, ec1_text, ec2_text, ce1_text, ce2_text)
            VALUES (?, ?, ?, ?, ?)
        """, (week_start, ec1, ec2, ce1, ce2))
        return cursor.lastrowid

# ============ 用户设置 ============

def get_user_settings():
    """获取用户设置"""
    with db_cursor() as cursor:
        cursor.execute("SELECT * FROM user_settings WHERE id = 1")
        row = cursor.fetchone()
        return dict(row) if row else None

def update_streak():
    """更新连续学习天数"""
    today = datetime.now().date()
    with db_cursor() as cursor:
        settings = get_user_settings()
        last_date = settings.get('last_practice_date')
        current_streak = settings.get('streak_days', 0)

        if last_date is None:
            new_streak = 1
        elif last_date == today.isoformat():
            new_streak = current_streak
        elif last_date == (today - timedelta(days=1)).isoformat():
            new_streak = current_streak + 1
        else:
            new_streak = 1

        cursor.execute("""
            UPDATE user_settings 
            SET streak_days = ?, last_practice_date = ?
            WHERE id = 1
        """, (new_streak, today.isoformat()))

        return new_streak

if __name__ == "__main__":
    init_db()
    print("数据库初始化完成！")

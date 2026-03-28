"""
CATTI二级笔译备考工具 - FastAPI主程序
"""

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime, timedelta
import json

from .database import (
    init_db, get_today_practice, create_daily_practice,
    save_submission, get_submissions_by_practice, get_recent_submissions,
    get_error_stats, get_user_settings, update_streak, get_daily_vocab
)
from .scorer import scorer
from .data_loader import get_daily_practice as load_daily_practice

app = FastAPI(title="CATTI二级笔译备考助手", version="1.0.0")

# CORS配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 初始化数据库
init_db()

# ============ Pydantic模型 ============

class SubmissionRequest(BaseModel):
    practice_id: int
    direction: str  # 'ec' or 'ce'
    user_translation: str

class VocabAddRequest(BaseModel):
    word: str
    definition: str
    example: str
    notes: Optional[str] = ""

# ============ 静态文件 ============

@app.get("/")
async def root():
    return FileResponse("static/index.html")

@app.get("/practice")
async def practice_page():
    return FileResponse("static/practice.html")

@app.get("/report")
async def report_page():
    return FileResponse("static/report.html")

# ============ API路由 ============

@app.get("/api/daily")
async def get_daily():
    """获取今日任务"""
    today = datetime.now().date().isoformat()
    practice = get_today_practice()

    if not practice:
        # 生成今日练习
        daily = load_daily_practice()
        practice_id = create_daily_practice(
            daily['ec']['text'],
            daily['ec']['source'],
            daily['ec'].get('source_url', ''),
            daily['ce']['text'],
            daily['ce']['source'],
            daily['ce'].get('source_url', '')
        )
        practice = get_today_practice()

    submissions = get_submissions_by_practice(practice['id']) if practice else []

    return {
        "date": datetime.now().strftime("%Y年%m月%d日"),
        "practice": practice,
        "submissions": submissions,
        "vocab": load_daily_practice()['vocab']
    }

@app.post("/api/submit")
async def submit_translation(req: SubmissionRequest):
    """提交译文并获取评分"""
    practice = get_today_practice()
    if not practice:
        raise HTTPException(status_code=404, detail="今日无练习")

    original_text = practice['ec_text'] if req.direction == 'ec' else practice['ce_text']

    # 评分
    scores, errors, optimized = scorer.score(
        original_text, req.user_translation, req.direction
    )

    # 保存
    submission_id = save_submission(
        req.practice_id, req.direction, req.user_translation,
        scores, optimized, errors
    )

    # 更新连续学习天数
    streak = update_streak()

    return {
        "submission_id": submission_id,
        "scores": scores,
        "errors": errors,
        "optimized": optimized,
        "streak": streak
    }

@app.get("/api/report/daily")
async def get_daily_report():
    """获取今日报告"""
    submissions = get_recent_submissions(days=1)
    stats = get_error_stats(days=1)
    settings = get_user_settings()

    if not submissions:
        return {
            "has_practice": False,
            "message": "今日还未开始练习"
        }

    report = scorer.generate_report(submissions)
    report['error_stats'] = stats
    report['streak'] = settings.get('streak_days', 0) if settings else 0
    report['has_practice'] = True

    return report

@app.get("/api/report/weekly")
async def get_weekly_report():
    """获取本周报告"""
    submissions = get_recent_submissions(days=7)
    stats = get_error_stats(days=7)

    if not submissions:
        return {
            "has_practice": False,
            "message": "本周还未开始练习"
        }

    report = scorer.generate_report(submissions)
    report['error_stats'] = stats
    report['total_submissions'] = len(submissions)

    # 计算各维度平均分
    dimensions = ['accuracy', 'fluency', 'logic', 'format']
    avg_scores = {}
    for dim in dimensions:
        scores = [s[f'{dim}_score'] for s in submissions if s.get(f'{dim}_score')]
        avg_scores[dim] = sum(scores) / len(scores) if scores else 0

    report['avg_dimensions'] = avg_scores

    return report

@app.get("/api/vocab")
async def get_vocabulary():
    """获取今日词汇"""
    daily = load_daily_practice()
    return daily['vocab']

@app.post("/api/vocab")
async def add_vocabulary(req: VocabAddRequest):
    """添加词汇到生词本"""
    from .database import add_vocab
    vocab_id = add_vocab(req.word, req.definition, req.example, req.notes)
    return {"id": vocab_id, "message": "已添加到生词本"}

@app.get("/api/vocab/book")
async def get_vocab_book():
    """获取生词本"""
    from .database import get_vocab_book
    return get_vocab_book()

@app.get("/api/status")
async def get_status():
    """获取学习状态"""
    settings = get_user_settings()
    today = datetime.now().date().isoformat()

    streak = settings.get('streak_days', 0) if settings else 0
    last_practice = settings.get('last_practice_date')

    # 检查今日完成情况
    practice = get_today_practice()
    today_completed = 0
    if practice:
        if practice.get('ec_completed'):
            today_completed += 1
        if practice.get('ce_completed'):
            today_completed += 1

    return {
        "streak": streak,
        "last_practice": last_practice,
        "today_completed": today_completed,
        "today_total": 2,
        "today_ec_done": practice.get('ec_completed', False) if practice else False,
        "today_ce_done": practice.get('ce_completed', False) if practice else False
    }

@app.get("/api/mock/weekly")
async def get_weekly_mock():
    """获取本周模拟考状态"""
    today = datetime.now()
    week_start = today - timedelta(days=today.weekday())
    week_start = week_start.date().isoformat()

    from .database import get_weekly_mock
    mock = get_weekly_mock(week_start)

    if not mock:
        from .data_loader import get_weekly_mock_questions
        questions = get_weekly_mock_questions()
        from .database import create_weekly_mock
        mock_id = create_weekly_mock(
            week_start,
            questions['ec1']['text'],
            questions['ec2']['text'],
            questions['ce1']['text'],
            questions['ce2']['text']
        )
        mock = get_weekly_mock(week_start)

    return mock

# ============ 健康检查 ============

@app.get("/health")
async def health_check():
    return {"status": "ok", "timestamp": datetime.now().isoformat()}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

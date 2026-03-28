# CATTI二级笔译备考助手

一款基于AI的CATTI二级笔译在线练习与批改系统。

## 功能特性

- ✅ **每日真题练习**：每日一篇英译汉 + 一篇汉译英
- ✅ **AI智能批改**：按官方评分标准打分，详细指出错误
- ✅ **四维评分体系**：准确性、流畅性、逻辑性、规范性
- ✅ **错误分类统计**：长难句、中式表达、用词术语、逻辑混乱
- ✅ **每日政经词汇**：每天10个CATTI必考词汇
- ✅ **学习报告**：每日/每周报告，追踪进步轨迹
- ✅ **每周模拟考**：周六周日开放完整模考
- ✅ **飞书提醒**：每日早8点飞书提醒练习

## 快速启动

### 1. 安装依赖

```bash
cd catti-tool
pip install -r requirements.txt
```

### 2. 启动服务

```bash
python -m app.main
```

或使用uvicorn：

```bash
uvicorn app.main:app --reload --port 8000
```

### 3. 打开浏览器

访问 http://localhost:8000

## 项目结构

```
catti-tool/
├── app/
│   ├── main.py           # FastAPI主程序
│   ├── database.py      # 数据库操作
│   ├── scorer.py        # AI评分引擎
│   ├── scheduler.py     # 定时任务
│   ├── feishu_notify.py # 飞书通知
│   └── data_loader.py   # 真题与词汇
├── static/
│   ├── index.html       # 首页/Dashboard
│   ├── practice.html    # 练习页面
│   └── report.html      # 报告页面
├── data/                # 数据目录（自动创建）
├── SPEC.md             # 规格说明书
└── README.md
```

## 评分标准

### 英译汉评分要点

| 维度 | 权重 | 说明 |
|------|------|------|
| 准确性 | 40% | 术语、词义、语序正确性 |
| 流畅性 | 30% | 表达地道，无chinglish |
| 逻辑性 | 20% | 句间逻辑、段落结构 |
| 规范性 | 10% | 格式、标点、术语统一 |

### 汉译英评分要点

| 维度 | 权重 | 说明 |
|------|------|------|
| 术语准确性 | 40% | 关键词汇翻译正确 |
| 英语地道性 | 30% | 表达符合英语习惯 |
| 逻辑连贯性 | 20% | 衔接自然、逻辑清晰 |
| 格式规范性 | 10% | 标点、大小写规范 |

## 内置真题库

- 涵盖政经、外交、社会、环境等热门话题
- 选自CATTI二级笔译历年真题
- 每日自动推送不同题目

## 每日词汇示例

- 供给侧结构性改革 → Supply-side structural reform
- 高质量发展 → High-quality development
- 碳达峰碳中和 → Carbon peak and carbon neutrality
- 人类命运共同体 → Community of shared future for mankind
- ...

## 定时提醒

服务启动后，每天早上8:00会自动发送提醒到飞书。

消息内容包括：
- 今日任务预览
- 完成状态
- 连续学习天数

---

**学贯东西，妙趣横生。** 📚✨

"""
CATTI二级笔译备考工具
启动脚本 - 使用Python直接运行
"""

import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# 初始化数据库
from app.database import init_db
print("初始化数据库...")
init_db()
print("✓ 数据库就绪")

# 导入并启动应用
print("启动Web服务...")
from app.main import app

if __name__ == "__main__":
    import uvicorn
    print("=" * 50)
    print("  CATTI二级笔译备考助手")
    print("  访问地址：http://localhost:8000")
    print("=" * 50)
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)

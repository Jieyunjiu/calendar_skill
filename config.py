"""配置模块。

只负责读取本地环境变量，保持逻辑简单直接。
"""

from pathlib import Path
import os

from dotenv import load_dotenv


# 优先加载项目根目录下的 .env 文件，方便本地直接运行。
load_dotenv(Path(__file__).resolve().parent / ".env")


class Settings:
    """应用配置。

    这里不做复杂的配置系统，只保留当前项目实际需要的字段，
    方便后续维护人员直接阅读和修改。
    """

    def __init__(self):
        self.client_id = os.getenv("CLIENT_ID", "")
        self.client_secret = os.getenv("CLIENT_SECRET", "")
        self.email_account = os.getenv("EMAIL_ACCOUNT", "")
        self.start_time = int(os.getenv("START_TIME", 8))
        self.end_time = int(os.getenv("END_TIME", 20))

settings = Settings()
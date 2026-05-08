import os

DATABASE_URL = os.getenv("DATABASE_URL", "mysql+pymysql://root:3146@localhost:3306/kaoyan")
SECRET_KEY = os.getenv("SECRET_KEY", "kaoyan-secret-key-change-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7  # 7 days

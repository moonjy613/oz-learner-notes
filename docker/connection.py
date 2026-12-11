from sqlalchemy import create_engine
from sqlalchemy.orm import sessionnmaker


DATABASE_URL = "mysql+pymysql://root:password@db:3306/fastapi"   # 3306: 기본 포트번호; 즉, db라는 서비스에 있는 3306포트에 연결하겠다

engine = create_engine(DATABASE_URL)

SessionFactory = sessionmaker(
    bind=engine,
    autoflust=False,
    autocommit=False,
    expire_on_commit=False,
)

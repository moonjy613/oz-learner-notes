from sqlalchemy import create_engine
from sqlalchemy.orm import sessionnmaker


DATABASE_URL = "mysql+pymysql://root:password@db:3306/fastapi"   # 3306: 기본 포트번호; 즉, db라는 서비스에 있는 3306포트에 연결하겠다

engine = create_engine(DATABASE_URL)

SessionFactory = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
    expire_on_commit=False,
)

# # [1] 세션 직접 생성하는 방식
# session = SessionFactory()
# session.execute()
# session.close()

# [2] 컨텍스트 매니저 (-> close 알아서 해준다)
# # with SessionFactory() as session:
#     ...

# # [3] 의존성 주입
# session = Depends(get_session)
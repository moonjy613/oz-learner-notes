# configuration(구성)
from pydantic_settings import BaseSettings, SettingsConfigDict

# 프로젝트 내에서 사용하는 설정값을 관리하는 클래스
class Settings(BaseSettings):
    openai_api_key: str # 대소문자 상관없지만, .env에서 사용했던 그 변수명 그대로 사용해야함

    model_config = SettingsConfigDict(
        env_file=".env"     # env_file이란 값에 .env를 가져와라 라는 뜻
    )

settings = Settings()   # 객체 만드는 순간 값을 바로 찾아서 넣어줌 (찾는 값이 없으면 없다고 에러남)
settings.openai_api_key # 좋은점: api키가 필요한 순간에 이걸 사용하면됨

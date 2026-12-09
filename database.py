from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "mysql+pymysql://ZdE6bLDVS5zJbZ6.root:Hw3TIN7qo3swWSAN@gateway01.ap-northeast-1.prod.aws.tidbcloud.com:4000/companydb"

engine = create_engine(DATABASE_URL, pool_pre_ping=True)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

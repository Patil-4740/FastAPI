# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker, declarative_base


# Database_url = 'sqlite:///./student_db'

# engine=create_engine(Database_url,connect_args={'check_same_thread':False})

# SessionLocal=sessionmaker(autocommit=False, autoflush=False, bind=engine)

# base=declarative_base()


from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


Database_url = "mysql+pymysql://root:Koli%405057@localhost/College"

engine = create_engine(Database_url)

SessionLocal = sessionmaker (autocommit=False, autoflush=False, bind=engine)

base = declarative_base()


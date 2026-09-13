from app.database.db import Base,engine
from app.models.user import User
from app.models.resume import Resume
from app.models.interview import Interview
from app.models.question import Question

Base.metadata.create_all(bind=engine)
print("Table Created")
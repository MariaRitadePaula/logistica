from database import engine
from models import Base  # seu arquivo onde estão as classes ORM

Base.metadata.create_all(engine)

print("Tabelas criadas com sucesso!")

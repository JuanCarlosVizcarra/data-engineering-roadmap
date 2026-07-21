from app.database.session import SessionLocal
from app.database.models import Customer

session = SessionLocal()

customer = Customer(
    name="Juan Carlos",
    city="Madrid"
)

session.add(customer)
session.commit()

print("Cliente insertado correctamente.")
from app.database.session import SessionLocal
from app.database.models import Customer


def load_customers(df):

    session = SessionLocal()

    for _, row in df.iterrows():

        customer = Customer(
            name=row["name"],
            city=row["city"]
        )

        session.add(customer)

    session.commit()
    session.close()

    print("Clientes cargados correctamente.")
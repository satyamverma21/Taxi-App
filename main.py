from fastapi import FastAPI, Depends
from uvicorn import run

from config import Config
from sqlmodel import create_engine, SQLModel, Session

from contextlib import asynccontextmanager
from utils import check_db_connection
from models import Driver


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Starting Taxi App \nChecking database connection.")
    check_db_connection()
    create_db_and_tables()
    yield
    print("Closing application. BYE!")


engine = create_engine(Config.DATABASE_URL, echo=True)
app = FastAPI(lifespan=lifespan)


def get_session():
    with Session(engine) as session:
        yield session


"""

#--------------MAIN------------------

# regiester as driver or rider 
# rider and driver register with their email
# driver regiester vehical info 

# rider create a pickup request 
- search with in 5km, if no driver in range, increase range and money of the ride 
- driver sees a pending request , can accept the request or reject
- when driver accepts the ride , request -> inprogress, rider location share.. still can cancel ride.. until you press accept ride btn. 
- after reaching destination the rider mark it as ride completed , acknowledge with rider , the rider press yes to end and pay the ride .

- change price according to ride.


- what if:
all rider rejects the request 
black list rider

- ???
? roles



#--------------STATE-------------------
- Driver
status: available/not available
vechical info: capacity + type + id + V number
Available requests
Completed requests
Vault: transactions history + total money 
rejected req list [optional]
accepted req list 

- Rider
pickup cord
dest cord
pessenger number
req list or Travel history: include driver details or available on request
Ride: request -> inprogress -> accepted -> completed | request-> inprogress-> cancel

#-----------------TECH----------------
FastAPI
SQLAlchemy 
Alembic 
JWT auth

? pytest + httpx AsyncClient

#-----------------ENDPOINTS-------------

1. AUTH





#--------------EXTRA------------------
# i will create a 2d grid to simulate this app

# can see bigger picture of the AI world
# mood of the driver 


"""


@app.get("/")
def index():
    return "welcome to Taxi app"





if __name__ == "__main__":

    run("main:app", port=Config.PORT, host=Config.HOST, reload=True)
    ...

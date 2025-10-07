from pymongo import MongoClient
from config import MONGO_PORT, MONGO_PASS, MONGO_USER, MONGO_AUTH_MECHANISM, MONGO_HOST


client = MongoClient(
    host=MONGO_HOST,
    port=MONGO_PORT,
    username=MONGO_USER,
    password=MONGO_PASS,
    authMechanism=MONGO_AUTH_MECHANISM,
)

db = client.todoDB
collection = db.task

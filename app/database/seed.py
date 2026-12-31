from datetime import datetime

from app.database.mongodb import user_collection
from app.core.config import ADMIN_NAME, ADMIN_EMAIL, ADMIN_PASSWORD
from app.core.password import hash_password


async def create_default_admin():

    admin = await user_collection.find_one({"email": ADMIN_EMAIL})

    if admin:
        return

    admin_data = {
        "name": ADMIN_NAME,
        "email": ADMIN_EMAIL,
        "password": hash_password(ADMIN_PASSWORD),
        "role": "admin",
        "status": "active",
        "created_at": datetime.utcnow()
    }

    await user_collection.insert_one(admin_data)

    print("Default Admin Created")
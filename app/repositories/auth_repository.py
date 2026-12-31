from app.database.mongodb import user_collection


async def get_user_by_email(email: str):
    return await user_collection.find_one({"email": email})


async def get_user_by_mobile(mobile_number: str):
    return await user_collection.find_one({"mobile_number": mobile_number})


async def create_user(user_data: dict):
    return await user_collection.insert_one(user_data)
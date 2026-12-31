from datetime import datetime
from fastapi import HTTPException

from app.repositories.auth_repository import (
    get_user_by_email,
    get_user_by_mobile,
    create_user,
)

from app.core.password import hash_password


async def register_service(request):

    # Check email
    user = await get_user_by_email(request.email)

    if user:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    # Check mobile
    mobile = await get_user_by_mobile(request.mobile_number)

    if mobile:
        raise HTTPException(
            status_code=400,
            detail="Mobile number already exists"
        )

    # Create user
    user_data = {
        "name": request.name,
        "email": request.email,
        "mobile_number": request.mobile_number,
        "password": hash_password(request.password),
        "company": request.company,
        "designation": request.designation,
        "role": "recruiter",
        "recruiter_type": request.recruiter_type,
        "status": "active",
        "created_at": datetime.utcnow()
    }

    await create_user(user_data)

    return {
        "message": "Recruiter registered successfully"
    }
from fastapi import Request, HTTPException, status
from fastapi.security.http import HTTPBearer, HTTPAuthorizationCredentials
from src.core.security import verify_access_token


class JWTBearer(HTTPBearer):
    """
    JWT Bearer token authentication middleware.
    """
    def __init__(self, auto_error: bool = True):
        super(JWTBearer, self).__init__(auto_error=auto_error)

    async def __call__(self, request: Request):
        credentials: HTTPAuthorizationCredentials = await super(JWTBearer, self).__call__(request)
        
        if credentials:
            if not credentials.scheme == "Bearer":
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN, 
                    detail="Invalid authentication scheme."
                )
            
            token = credentials.credentials
            
            # Verify the token
            payload = verify_access_token(token)
            
            # Store the user info in the request for later use
            request.state.user = payload
            return token
        else:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN, 
                detail="Invalid authorization code."
            )


# Alternative dependency for routes that need authentication
async def jwt_required(request: Request):
    """
    Dependency to check if JWT token is present and valid.
    """
    auth_header = request.headers.get("Authorization")
    
    if not auth_header or not auth_header.startswith("Bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    token = auth_header.split(" ")[1]
    
    # Verify the token
    payload = verify_access_token(token)
    
    # Store the user info in the request for later use
    request.state.user = payload
    
    return payload
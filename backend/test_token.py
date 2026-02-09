from src.core.security import verify_token

# Test token validation
token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJ0ZXN0dXNlcjc4OUBleGFtcGxlLmNvbSIsImV4cCI6MTc3MDUwMzE2M30.v1DRroZ0VfEZWy3rocYJPRPNHQjhdGPnZgEydwipi-c"

result = verify_token(token)
print(f"Token validation result: {result}")

if result:
    email = result.get("sub")
    print(f"Extracted email: {email}")
else:
    print("Token is invalid")
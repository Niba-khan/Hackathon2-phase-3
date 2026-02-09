# Deployment Configuration

## Vercel Configuration (vercel.json)
```json
{
  "version": 2,
  "builds": [
    {
      "src": "src/main.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "src/main.py"
    }
  ]
}
```

## Railway Configuration
Create a `Dockerfile`:
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

And a `railway.json`:
```json
{
  "build": {
    "builder": "DOCKERFILE",
    "dockerfilePath": "Dockerfile"
  },
  "deploy": {
    "restartPolicy": "always",
    "restartPolicyMaxRetries": 3
  }
}
```

## Local Deployment
To run locally:
```bash
# Install dependencies
pip install -r requirements.txt

# Set environment variables
export NEON_DB_URL=your_database_url
export BETTER_AUTH_SECRET=your_secret
export BETTER_AUTH_URL=your_frontend_url

# Run the application
uvicorn src.main:app --host 0.0.0.0 --port 8000
```

## Environment Variables for Deployment
Make sure to set these environment variables in your deployment environment:
- `NEON_DB_URL`: PostgreSQL connection string for Neon database
- `BETTER_AUTH_SECRET`: Secret key for JWT signing
- `BETTER_AUTH_URL`: Frontend URL for authentication redirect
- `ACCESS_TOKEN_EXPIRE_MINUTES`: JWT expiration time in minutes (default: 10080 for 7 days)
# 🚀 Deployment Guide: Gemini Data Science Platform

This guide outlines the steps to deploy the application to a cloud environment.

## 1. Prerequisites
- **GitHub Repository**: Push this code to a private GitHub repo.
- **Gemini API Key**: You need a valid Google Gemini API Key.
- **PostgreSQL Database**: A cloud-hosted database (e.g., Neon.tech, AWS RDS, Supabase).

## 2. Environment Variables
Set the following secrets in your deployment platform:

```bash
DATABASE_URL="postgresql://user:password@host:port/dbname?sslmode=require"
GEMINI_API_KEY="your_api_key"
SECRET_KEY="random_secure_string"
```

## 3. Deploying to Streamlit Cloud (Recommended)
1. Go to [share.streamlit.io](https://share.streamlit.io/).
2. Click **"New App"**.
3. Select your GitHub repository.
4. Set **Main file path** to `app.py`.
5. Click **"Advanced Settings"** and paste your secrets.
6. Click **"Deploy!"**.

## 4. Deploying via Docker
Build the container:
```bash
docker build -t ds-platform .
```
Run the container:
```bash
docker run -p 8501:8501 --env-file .env ds-platform
```

## 5. Post-Deployment Checks
1. Log in as Admin.
2. Go to **Admin Dashboard**.
3. Verify that stats are loading.
4. Start a chat with the **Data Understanding Agent**.

## Troubleshooting
- **Logs**: Check `logs/app.log` (if persistent storage is enabled) or console output.
- **DB Connection**: Ensure your cloud DB allows connections from the Streamlit Cloud IP (set `0.0.0.0/0` for testing).
- **Dependencies**: Ensure `requirements.txt` is updated.

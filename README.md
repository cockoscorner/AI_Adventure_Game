# 🧙 AI-Generated Choose Your Own Adventure Game

This project is a dynamic, AI-powered "Choose Your Own Adventure" game using OpenAI + LangChain + FastAPI.

## Features

- AI-generated infinite branching stories
- LangChain prompt & memory management
- React frontend + Tailwind CSS
- GitHub Actions CI setup

## Run Locally

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

## Deployment
- Backend: Render
- Frontend: Vercel (set root to /frontend)

## License
MIT

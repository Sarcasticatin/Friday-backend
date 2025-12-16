# Friday Backend – Phase 1

This is the Phase 1 backend (AI Brain) for the Friday / Jarvis assistant.

## What this backend does
- Receives text from Android app
- Sends it to OpenAI
- Returns Friday-style reply (Hinglish, cinematic)

## Deploy (Railway – easiest)
1. Go to https://railway.app
2. New Project → Deploy from ZIP
3. Upload this ZIP
4. Add Environment Variable:
   OPENAI_API_KEY = your_openai_key_here
5. Deploy

## API Endpoint
POST /message
Body:
{
  "user_text": "Hello Friday"
}

Response:
{
  "bot_reply": "Jarvis-style reply"
}

## Test
Open browser:
https://YOUR_BACKEND_URL/

You should see:
Friday Backend Phase 1 is alive, Boss.

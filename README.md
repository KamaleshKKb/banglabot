# BanglaBot 🚀

**AI Sales Agent for Bengali Social Commerce**

BanglaBot is a Messenger chatbot that replies to customers in Bengali and Banglish — built for Facebook-based e-commerce sellers in Bangladesh.

## Features
- Bengali & Banglish AI replies (Google Gemini)
- Facebook Messenger webhook
- Health check endpoint for Render
- Environment-based configuration

## Quick Start
1. `pip install -r requirements.txt`
2. Copy `.env.example` to `.env` and fill keys
3. `python app.py`

## Deploy on Render
- Connect this repo as a Web Service
- Build: `pip install -r requirements.txt`
- Start: `gunicorn app:app --bind 0.0.0.0:$PORT`
- Add env vars from `.env.example`

## Support
kamalesh.leads@gmail.com

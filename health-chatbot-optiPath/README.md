🚀 Quick Start
Setup the demo:

bash
python setup_demo.py
Start the application:

bash
python start_demo.py
Access the demo:

Main Demo: http://localhost:5000

Admin Dashboard: http://localhost:5000/admin

🎯 Demo Features
Main Chatbot Interface
✅ Interactive chat with AI responses

✅ English & Hindi language support

✅ Sample query buttons for quick testing

✅ Location-based symptom tracking

✅ Real-time outbreak alerts

✅ Live statistics panel

Admin Dashboard
✅ Government health alert monitoring

✅ Real-time user statistics

✅ Emergency contact information

✅ Alert filtering and management

✅ System activity logs

Technical Features
✅ WhatsApp webhook integration

✅ Multilingual NLP processing

✅ SQLite database with real data

✅ Location-based clustering algorithm

✅ Government API simulation

✅ Privacy-compliant data handling

📱 For WhatsApp Integration
Get Twilio credentials:

Sign up at https://www.twilio.com

Get your Account SID and Auth Token

Set up WhatsApp Sandbox

Configure ngrok:

bash
ngrok http 5000
Update Twilio webhook:

Use your ngrok URL + /whatsapp_webhook

Example: https://abc123.ngrok.io/whatsapp_webhook

🎭 Presentation Tips
Live Demo Sequence:
Start with English health query: "I have fever and cough"

Switch to Hindi: "मुझे सिरदर्द है"

Enable location sharing and ask: "I have fever" (triggers alert)

Show admin dashboard with generated alerts

Demonstrate real-time statistics

Key Talking Points:
🏆 Unique Feature: Location-based outbreak detection

🌐 Accessibility: Works on any phone via WhatsApp/SMS

🇮🇳 Local Focus: Hindi language support

📊 Government Integration: Real-time health data APIs

🔒 Privacy: Opt-in location sharing, minimal data

Demo
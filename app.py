from flask import Flask, request, jsonify
from flask_cors import CORS
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(_name_)
CORS(app)

# Core chatbot logic (expand this as you wish)
def chatbot_reply(user_query):
    query = user_query.lower().strip()
    # Simple intent examples; expand as needed
    if "fever symptoms" in query or "fever" in query:
        return "Common symptoms include high temperature, headache, weakness."
    elif "polio" in query and "vaccine" in query:
        return "Children should get the polio vaccine at birth, 6 weeks, 10 weeks, and 14 weeks."
    elif "dengue" in query:
        return "Currently, there is no routine dengue vaccine available in India."
    elif "पोलियो" in query:
        return "बच्चों को पोलियो का टीका जन्म के समय, 6 सप्ताह, 10 सप्ताह और 14 सप्ताह पर लगवाना चाहिए।"
    elif "बुखार" in query:
        return "बुखार के लक्षणों में तेज़ बुखार, सिरदर्द और कमजोरी शामिल हैं।"
    else:
        return "Sorry, I don't have information on that. Please consult a health worker."

######################################################
# Webhook endpoint for Twilio WhatsApp integration
######################################################
@app.route("/whatsapp_webhook", methods=["POST"])
def whatsapp_webhook():
    incoming_msg = request.values.get('Body', '').strip()
    resp = MessagingResponse()
    reply = chatbot_reply(incoming_msg)
    resp.message(reply)
    return str(resp)

######################################################
# (Optional) Endpoint for web frontend demo/testing
######################################################
@app.route("/chatbot", methods=["POST"])
def web_chatbot():
    user_query = request.json.get("query", "").strip()
    reply = chatbot_reply(user_query)
    # Language detection - simple
    if any(c in user_query for c in "अआइईउऊएऐओऔकखगघचछजझटठडढणतथदधनपफबभमयरलवशषसह"):
        lang = "hi"
    else:
        lang = "en"
    response = {
        "answer": reply,
        "language": lang,
        "intent": None,  # add intent detection if you expand logic
        "confidence": 0.8  # mocked value
    }
    return jsonify(response)

if _name_ == '_main_':
    app.run(debug=True)
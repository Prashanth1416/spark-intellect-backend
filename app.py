from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_mail import Mail, Message

app = Flask(__name__)
CORS(app)

# 🔐 Gmail SMTP Configuration (Stable)
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'prashanthofficial634@gmail.com'   # 🔥 Replace
app.config['MAIL_PASSWORD'] = 'vklmncemmgjnjidk'     # 🔥 Replace (App Password)
    
mail = Mail(app)

# 🚀 Contact Form API
@app.route('/send-message', methods=['POST'])
def send_message():
    try:
        data = request.get_json()

        name = data.get('name')
        email = data.get('email')
        phone = data.get('phone')
        message = data.get('message')

        print("📩 Incoming Data:", name, email, phone, message)

        # 📧 Email to YOU (Admin)
        msg = Message(
            subject=f"🚀 New Inquiry from {name}",
            sender=("Spark Intellect", app.config['MAIL_USERNAME']),
            recipients=[app.config['MAIL_USERNAME']]
        )

        msg.body = f"""
🔥 New Website Inquiry

👤 Name: {name}
📧 Email: {email}
📱 Phone: {phone}

💬 Message:
{message}
"""

        mail.send(msg)

        # 📩 Auto-reply to USER
        reply = Message(
            subject="Thank You for Contacting Spark Intellect",
            sender=("Spark Intellect", app.config['MAIL_USERNAME']),
            recipients=[email]
        )

        reply.body = f"""
Hi {name},

Thank you for your valuable time. Our team will contact you shortly.

We appreciate your interest in Spark Intellect 🚀

Best Regards,  
Spark Intellect Team  
🌐 www.sparkintellect.in
"""

        mail.send(reply)

        print("✅ Emails sent successfully!")

        return jsonify({
            "status": "success",
            "message": "Message sent successfully!"
        })

    except Exception as e:
        print("❌ ERROR:", str(e))
        return jsonify({
            "status": "error",
            "message": str(e)
        })

# ▶️ Run Server
if __name__ == '__main__':
    app.run(debug=True)
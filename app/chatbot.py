def get_chatbot_response(message):
    message = message.lower().strip()

    faqs = {
        "hello": (
            "Hello! Welcome to Smart Campus Helpdesk. "
            "How can I help you?"
        ),
        "hi": (
            "Hi! How can I help you today?"
        ),
        "wifi": (
            "For WiFi issues, please create a helpdesk "
            "ticket with your location and device details."
        ),
        "password": (
            "For password-related issues, contact the "
            "college IT support team."
        ),
        "library": (
            "For library-related queries, please contact "
            "the college library department."
        ),
        "hostel": (
            "For hostel-related issues, please contact "
            "the hostel administration."
        ),
        "fees": (
            "For fee-related queries, contact the college "
            "accounts department."
        ),
        "admission": (
            "For admission-related queries, contact the "
            "college admission office."
        ),
        "ticket": (
            "You can create a new support ticket using "
            "the Create Ticket section."
        ),
        "thank you": (
            "You're welcome! Let us know if you need more help."
        )
    }

    for keyword, response in faqs.items():
        if keyword in message:
            return response

    return (
        "Sorry, I couldn't understand your question. "
        "Please create a support ticket for further assistance."
    )

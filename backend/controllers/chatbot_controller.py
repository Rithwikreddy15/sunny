from flask import request, jsonify
from models.course_model import Course
import re

def ask_chatbot():
    data = request.get_json()
    query = data.get("query", "").lower()

    # Normalize query
    query = re.sub(r'[^\w\s]', '', query)
    
    # Check for basic greetings
    if any(word in query for word in ["hello", "hi", "hey"]):
        return jsonify({"answer": "Hello! I am your University Virtual Assistant. I can help you with course details, fees, and the registration process. What would you like to know?"}), 200

    # Course details and fees
    if "course" in query or "fee" in query or "duration" in query:
        courses = Course.query.all()
        
        # Check if asking about a specific course
        for course in courses:
            if course.course_name.lower() in query or any(word in query.split() for word in course.course_name.lower().split()):
                return jsonify({"answer": f"The '{course.course_name}' course lasts for {course.duration} and the total fee is ${course.fees}. It is taught by {course.instructor}."}), 200
        
        # General courses query
        course_names = [c.course_name for c in courses[:3]]
        return jsonify({"answer": f"We offer various courses including {', '.join(course_names)} and more. Are you looking for a specific course fee or duration?"}), 200

    # Registration Process
    if "register" in query or "apply" in query or "process" in query or "step" in query:
        return jsonify({"answer": "The registration process takes 3 easy steps: 1) Complete your Student Profile. 2) Upload your 5 required documents. 3) Select and Register for a Course. After that, an admin will review your profile and issue an Offer Letter!"}), 200

    # Status / Approval
    if "status" in query or "pending" in query or "approve" in query:
        answer_text = (
            "Once you submit a course registration, it goes into 'Pending Review' status. "
            "Our administrative team reviews your profile and documents. If approved, "
            "the registration moves to 'Approved - Payment Pending' and the payment page becomes available."
        )
        return jsonify({"answer": answer_text}), 200

    # Support / Contact
    if "contact" in query or "support" in query or "help" in query:
        return jsonify({"answer": "For technical support, please contact admin@example.com or use the portal's support widget. We typically reply within 24 hours."}), 200

    # Fallback
    return jsonify({"answer": "I'm not quite sure about that. I specialize in answering questions about our course fees, durations, the registration process, and application status. Could you try rephrasing?"}), 200

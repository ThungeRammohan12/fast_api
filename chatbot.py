import re

class ChatBot:
    def __init__(self, db_service):
        self.db_service = db_service

    def detect_intent(self, message: str):
        msg = message.lower()

        if any(x in msg for x in ["hi", "hello", "hey"]):
            return "greeting"
        elif "list" in msg or "show courses" in msg:
            return "list"
        elif "search" in msg or "find" in msg:
            return "search"
        elif "enroll" in msg or "join" in msg:
            return "enroll"
        elif "bye" in msg or "exit" in msg:
            return "exit"
        else:
            return "unknown"

    def find_courses(self, db, keyword: str):
        keyword = keyword.lower()
        courses = self.db_service.get_all_courses(db)
        matched = [c for c in courses if keyword in c.keywords.lower()]
        return matched

    def process_message(self, db, session_id: str, message: str):
        intent = self.detect_intent(message)

        if intent == "greeting":
            return intent, "Hello! How can I assist you today?"
        elif intent == "list":
            courses = self.db_service.get_all_courses(db)
            if not courses:
                return intent, "No courses available."
            course_names = ", ".join([c.name for c in courses])
            return intent, f"Available courses: {course_names}"
        elif intent == "search":
            match = re.search(r"search\s+(\w+)", message.lower())
            if match:
                keyword = match.group(1)
                found = self.find_courses(db, keyword)
                if found:
                    return intent, f"Courses found: {', '.join([c.name for c in found])}"
                return intent, f"No courses found for '{keyword}'."
            return intent, "Please specify what to search for."
        elif intent == "enroll":
            return intent, "To enroll, please provide course code and student details."
        elif intent == "exit":
            return intent, "Goodbye! Have a great day."
        else:
            return intent, "Sorry, I didn't understand that. Please try again."

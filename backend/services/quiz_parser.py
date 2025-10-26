import json
from bs4 import BeautifulSoup
from typing import List, Dict, Any


class QuizParser:
    """Parser for Coursera quizzes and exams"""
    
    @staticmethod
    def parse_quiz(quiz_html: str) -> Dict[str, Any]:
        """Parse a quiz from HTML"""
        soup = BeautifulSoup(quiz_html, "html.parser")
        
        questions = []
        
        # Find all question elements
        question_elements = soup.find_all("div", class_="question")
        
        for q_elem in question_elements:
            question_data = QuizParser._parse_question(q_elem)
            if question_data:
                questions.append(question_data)
        
        return {
            "total_questions": len(questions),
            "questions": questions
        }
    
    @staticmethod
    def _parse_question(q_elem) -> Dict[str, Any]:
        """Parse a single question"""
        question_text = q_elem.find("div", class_="question-text")
        if not question_text:
            return None
        
        question_type = QuizParser._detect_question_type(q_elem)
        
        question_data = {
            "type": question_type,
            "question": question_text.get_text().strip(),
            "options": [],
            "correct_answers": [],
            "explanation": ""
        }
        
        # Parse options
        options = q_elem.find_all("li", class_="option")
        for option in options:
            option_text = option.get_text().strip()
            is_correct = "correct" in option.get("class", [])
            
            question_data["options"].append(option_text)
            if is_correct:
                question_data["correct_answers"].append(option_text)
        
        # Parse explanation if available
        explanation_elem = q_elem.find("div", class_="explanation")
        if explanation_elem:
            question_data["explanation"] = explanation_elem.get_text().strip()
        
        return question_data
    
    @staticmethod
    def _detect_question_type(q_elem) -> str:
        """Detect the type of question (multiple choice, checkbox, etc.)"""
        # Multiple choice
        radio_buttons = q_elem.find_all("input", type="radio")
        if radio_buttons:
            return "multiple_choice"
        
        # Checkboxes
        checkboxes = q_elem.find_all("input", type="checkbox")
        if checkboxes:
            return "checkbox"
        
        # Text input
        text_inputs = q_elem.find_all("input", type="text")
        if text_inputs:
            return "text_input"
        
        # Programming
        code_blocks = q_elem.find_all("pre", class_="code")
        if code_blocks:
            return "programming"
        
        return "unknown"


def parse_quiz_from_json(quiz_json: str) -> Dict[str, Any]:
    """Parse quiz from JSON format"""
    try:
        data = json.loads(quiz_json)
        # Parse Coursera quiz JSON structure
        # Implementation depends on actual Coursera API structure
        return data
    except Exception as e:
        print(f"Error parsing quiz JSON: {e}")
        return {}

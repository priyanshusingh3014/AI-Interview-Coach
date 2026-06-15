import re
import os
import json
from pathlib import Path

from config.pythonpath import add_local_venv_site_packages

add_local_venv_site_packages()

import certifi
import requests
import urllib3
from dotenv import load_dotenv

# Load environment variables from .env file
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

# Import LangGraph workflows
LANGGRAPH_IMPORT_ERROR = None
try:
    from .ai_workflows import (
        question_generation_graph,
        answer_evaluation_graph,
        report_generation_graph,
        QuestionGenerationState,
        AnswerEvaluationState,
        ReportGenerationState,
    )
    LANGGRAPH_AVAILABLE = True
    print("LangGraph workflows loaded successfully")
except ImportError as e:
    LANGGRAPH_IMPORT_ERROR = e
    print(f"LangGraph not available. AI question generation is disabled: {e}")
    LANGGRAPH_AVAILABLE = False


DIFFICULTY_ALIASES = {
    "Moderate": "Medium",
}


def _canonical_difficulty(difficulty):
    return DIFFICULTY_ALIASES.get(difficulty, difficulty)



def _normalize_question(text):
    return re.sub(r'\s+', ' ', text.strip().lower())


def _parse_json_object(text):
    if not text:
        return None

    cleaned = text.strip()
    cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"\s*```$", "", cleaned)

    try:
        parsed = json.loads(cleaned)
        return parsed if isinstance(parsed, dict) else None
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", cleaned, flags=re.DOTALL)
        if not match:
            return None
        try:
            parsed = json.loads(match.group(0))
            return parsed if isinstance(parsed, dict) else None
        except json.JSONDecodeError:
            return None


def generate_question(role, difficulty, previous_questions=None, interview_mode=None):
    """
    Generate a fresh interview question with LangGraph + OpenRouter only.

    This function does not select from a stored question bank. The generated
    question is saved only after the LLM creates it so the user's answer can be
    evaluated and included in the final report.
    """
    interview_mode = interview_mode or "Technical"
    difficulty = _canonical_difficulty(difficulty)
    previous_question_list = list(previous_questions or [])
    previous_question_keys = {
        _normalize_question(question)
        for question in previous_question_list
    }

    if not LANGGRAPH_AVAILABLE:
        detail = f" Import error: {LANGGRAPH_IMPORT_ERROR}" if LANGGRAPH_IMPORT_ERROR else ""
        raise RuntimeError(
            "AI question generation requires LangGraph and OpenRouter. Install/configure LangGraph, OPENROUTER_API_KEY, and AI_MODEL, then restart the Django server."
            f"{detail}"
        )

    print("Using LangGraph + OpenRouter question generation workflow...")
    try:
        initial_state = {
            "role": role,
            "difficulty": difficulty,
            "interview_mode": interview_mode,
            "previous_questions": previous_question_list,
            "generated_question": None,
            "final_question": None,
            "source": "",
            "retry_count": 0,
            "max_retries": 3,
            "validation_error": "",
        }

        result = question_generation_graph.invoke(initial_state)
        final_question = result.get("final_question")

        if final_question:
            question_text = final_question.get("question", "")
            if _normalize_question(question_text) not in previous_question_keys:
                print(f"Question from {result.get('source', 'langgraph')}: {question_text[:60]}...")
                return {
                    "question": question_text,
                    "expected_answer": final_question.get("expected_answer", "Provide a clear interview answer."),
                }
    except Exception as e:
        print(f"LangGraph question generation error: {e}.")

    raise RuntimeError(
        "AI question generation failed. The app only asks model-generated questions. Check OPENROUTER_API_KEY and AI_MODEL in .env, then restart the Django server."
    )


# OpenRouter API Configuration
OPENROUTER_API_KEY = os.getenv('OPENROUTER_API_KEY')
OPENROUTER_BASE_URL = os.getenv('OPENROUTER_BASE_URL', 'https://openrouter.ai/api/v1')
AI_MODEL = os.getenv('AI_MODEL', 'meta-llama/llama-2-7b-chat')
OPENROUTER_VERIFY_SSL = os.getenv("OPENROUTER_VERIFY_SSL", "true").strip().lower() not in {
    "0", "false", "no", "off"
}


def _openrouter_verify_setting():
    if OPENROUTER_VERIFY_SSL:
        return certifi.where()
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
    return False


def call_openrouter_api(messages, temperature=0.7, max_tokens=500):
    """
    Call OpenRouter API and return the response text.
    
    Args:
        messages: List of message dicts with 'role' and 'content'
        temperature: Creativity level (0-1)
        max_tokens: Maximum response length
    
    Returns:
        str: API response text, or None if the API call fails
    """
    if not OPENROUTER_API_KEY:
        print("OPENROUTER_API_KEY not set in .env file")
        return None
    
    try:
        headers = {
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "HTTP-Referer": "http://localhost:8000",
            "X-Title": "AI Interview Coach",
            "Content-Type": "application/json"
        }
        
        data = {
            "model": AI_MODEL,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens
        }
        
        response = requests.post(
            f"{OPENROUTER_BASE_URL}/chat/completions",
            headers=headers,
            json=data,
            verify=_openrouter_verify_setting(),
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            return result['choices'][0]['message']['content']
        else:
            print(f"OpenRouter API Error: {response.status_code}")
            print(response.text)
            return None
            
    except Exception as e:
        print(f"Error calling OpenRouter API: {str(e)}")
        return None


def _words(text):
    return set(re.findall(r"[a-zA-Z0-9_+#]+", text.lower()))


def evaluate_answer(question, expected_answer, user_answer):
    """
    Evaluate user's answer using LangGraph workflow.
    
    Multi-step AI pipeline:
    1. Extract key concepts
    2. Analyze semantic similarity
    3. Assess answer quality
    4. Generate feedback
    5. Calculate final score
    6. Generate better answer
    
    Args:
        question: The interview question
        expected_answer: The expected/reference answer
        user_answer: User's actual answer
    
    Returns:
        dict: Contains 'score' (0-10), 'feedback', 'better_answer'
    """
    
    # Use LangGraph workflow if available
    if LANGGRAPH_AVAILABLE:
        print("Using LangGraph Answer Evaluation Workflow...")
        try:
            initial_state = {
                "question": question,
                "expected_answer": expected_answer,
                "user_answer": user_answer,
                "extracted_concepts": [],
                "semantic_analysis": {},
                "similarity_score": 0.5,
                "quality_assessment": "Fair",
                "feedback": "Good attempt.",
                "final_score": 5,
                "better_answer": expected_answer
            }
            
            # Run workflow
            result = answer_evaluation_graph.invoke(initial_state)
            
            print(f"Answer evaluated via LangGraph: Score {result['final_score']}/10")
            return {
                "score": result["final_score"],
                "feedback": result["feedback"],
                "better_answer": result["better_answer"],
            }
        except Exception as e:
            print(f"LangGraph error: {e}, falling back to direct API")
    
    # Fallback: Try direct OpenRouter API call
    if OPENROUTER_API_KEY:
        prompt = f"""You are an expert technical interviewer. Evaluate this answer on a scale of 0-10.

Question: {question}

Expected/Reference Answer: {expected_answer}

User's Answer: {user_answer}

Provide JSON response:
{{
    "score": <0-10 integer>,
    "feedback": "<brief improvement suggestion>",
    "better_answer": "<improved version or reference>"
}}"""

        messages = [{"role": "user", "content": prompt}]
        response_text = call_openrouter_api(messages, temperature=0.3, max_tokens=300)
        response_json = _parse_json_object(response_text)

        if response_json:
            try:
                score = int(response_json.get("score", 5))
            except (TypeError, ValueError):
                score = 5
            return {
                "score": max(0, min(10, score)),
                "feedback": response_json.get("feedback", "Good attempt."),
                "better_answer": response_json.get("better_answer", expected_answer),
            }
    
    # Fallback: Local keyword-matching algorithm
    print("Using local keyword matching algorithm...")
    answer_words = _words(user_answer)
    expected_words = {word for word in _words(expected_answer) if len(word) > 4}
    matched = expected_words.intersection(answer_words)

    if not expected_words:
        accuracy = 5
    else:
        accuracy = round((len(matched) / len(expected_words)) * 10)

    word_count = len(user_answer.split())
    clarity = 4
    if word_count >= 20:
        clarity += 2
    if word_count >= 35:
        clarity += 1
    if "." in user_answer or "," in user_answer:
        clarity += 1
    if any(marker in user_answer.lower() for marker in ["example", "for example", "like", "used"]):
        clarity += 1

    score = max(3, min(10, round((accuracy + clarity) / 2)))

    if score >= 8:
        feedback = "Strong answer. You explained the concept clearly and included useful technical detail."
    elif score >= 6:
        feedback = "Good attempt. Your answer is understandable, but add more exact terms and a small example."
    else:
        feedback = "Your answer is incomplete. Focus on the definition, purpose, and one practical example."

    return {
        "score": score,
        "feedback": feedback,
        "better_answer": expected_answer,
    }

def generate_final_report(session):
    """
    Generate final performance report using LangGraph workflow.
    
    Multi-step analysis:
    1. Analyze session performance
    2. Identify strong areas
    3. Identify weak areas
    4. Generate recommendations
    5. Compile final report
    
    Args:
        session: InterviewSession object
    
    Returns:
        str: Final performance report
    """
    
    questions = session.questions.all()
    all_questions_data = [
        {
            "question": q.question,
            "score": q.score,
            "feedback": q.feedback
        }
        for q in questions
    ]
    
    # Use LangGraph workflow if available
    if LANGGRAPH_AVAILABLE:
        print("Using LangGraph Report Generation Workflow...")
        try:
            initial_state = {
                "session_id": session.id,
                "role": session.role,
                "difficulty": session.get_difficulty_display(),
                "interview_mode": session.interview_mode,
                "all_questions": all_questions_data,
                "total_score": 0,
                "average_score": 0,
                "strong_areas": [],
                "weak_areas": [],
                "recommendations": [],
                "final_report": ""
            }
            
            # Run workflow
            result = report_generation_graph.invoke(initial_state)
            
            print(f"Report generated via LangGraph: Avg score {result['average_score']:.1f}/10")
            return result["final_report"]
        except Exception as e:
            print(f"LangGraph error: {e}, falling back to direct generation")
    
    # Fallback: Generate report directly
    print("Generating report directly...")
    avg = session.average_score()
    difficulty_label = session.get_difficulty_display()

    weak_questions = [q.question for q in questions if q.score < 7]
    strong_questions = [q.question for q in questions if q.score >= 7]

    report = f"""
AI INTERVIEW COACH - PERFORMANCE REPORT

Interview Summary
-----------------
Role: {session.role}
Interview Mode: {session.interview_mode}
Difficulty: {difficulty_label}
Date: {session.created_at.strftime('%Y-%m-%d %H:%M')}

Performance Metrics
------------------
Total Questions: {questions.count()}
Average Score: {avg:.1f}/10
Total Score: {session.total_score}/{questions.count() * 10}
Progress: {session.progress_percent()}%

Strong Areas ({len(strong_questions)})
--------------
{chr(10).join('- ' + q[:60] for q in strong_questions[:5]) or '- No strong areas identified yet'}

Areas for Improvement ({len(weak_questions)})
---------------------
{chr(10).join('- ' + q[:60] for q in weak_questions[:5]) or '- No weak areas identified'}

Recommendations
---------------
""".strip()

    if avg >= 8:
        report += """
1. Excellent performance! Keep practicing advanced topics
2. Focus on edge cases and complex scenarios  
3. Try harder difficulty level in next interview
"""
    elif avg >= 6:
        report += """
1. Good foundation! Review weak areas in detail
2. Practice more real-world examples
3. Study key concepts more thoroughly
"""
    else:
        report += """
1. Focus on fundamentals of this role
2. Review concept definitions and core principles
3. Practice with easier questions first
"""

    report += f"""

Generated by AI Interview Coach with LangGraph
Session ID: {session.id}
    """.strip()
    
    return report

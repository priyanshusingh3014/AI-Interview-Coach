from unittest.mock import patch

from django.test import SimpleTestCase

from . import ai_service
from .ai_workflows import route_after_question_validation, validate_generated_question


class QuestionGenerationTests(SimpleTestCase):
    def test_generate_question_uses_langgraph_runtime_generation(self):
        with patch.object(ai_service, "LANGGRAPH_AVAILABLE", True), patch.object(
            ai_service, "question_generation_graph"
        ) as graph:
            graph.invoke.return_value = {
                "final_question": {
                    "question": "How would you optimize Django ORM queries in a slow dashboard?",
                    "expected_answer": "Use select_related, prefetch_related, indexes, query inspection, and pagination.",
                },
                "source": "openrouter_langgraph",
            }

            result = ai_service.generate_question(
                "Django Developer",
                "Hard",
                previous_questions=["What is Django ORM?"],
                interview_mode="Technical",
            )

        self.assertEqual(
            result["question"],
            "How would you optimize Django ORM queries in a slow dashboard?",
        )
        graph.invoke.assert_called_once()
        initial_state = graph.invoke.call_args.args[0]
        self.assertEqual(initial_state["role"], "Django Developer")
        self.assertEqual(initial_state["difficulty"], "Hard")
        self.assertEqual(initial_state["interview_mode"], "Technical")
        self.assertEqual(initial_state["previous_questions"], ["What is Django ORM?"])

    def test_repeated_llm_question_is_rejected_for_retry(self):
        state = {
            "role": "Django Developer",
            "difficulty": "Easy",
            "interview_mode": "Technical",
            "previous_questions": ["What is Django ORM?"],
            "generated_question": {
                "question": "What is Django ORM?",
                "expected_answer": "Django ORM maps Python models to database tables and supports queries using Python.",
            },
            "final_question": None,
            "source": "openrouter_langgraph",
            "retry_count": 1,
            "max_retries": 3,
            "validation_error": "",
        }

        updated_state = validate_generated_question(state)

        self.assertIsNone(updated_state["final_question"])
        self.assertIn("repeated", updated_state["validation_error"])
        self.assertEqual(route_after_question_validation(updated_state), "retry")

    def test_generic_question_is_rejected_for_retry(self):
        state = {
            "role": "Python Developer",
            "difficulty": "Easy",
            "interview_mode": "Technical",
            "previous_questions": [],
            "generated_question": {
                "question": "Explain an important Python Developer concept.",
                "expected_answer": "A strong answer should explain a relevant concept with definition, use case, and example.",
            },
            "final_question": None,
            "source": "openrouter_langgraph",
            "retry_count": 1,
            "max_retries": 3,
            "validation_error": "",
        }

        updated_state = validate_generated_question(state)

        self.assertIsNone(updated_state["final_question"])
        self.assertIn("generic", updated_state["validation_error"])
        self.assertEqual(route_after_question_validation(updated_state), "retry")

    def test_real_technical_question_is_accepted(self):
        state = {
            "role": "Django Developer",
            "difficulty": "Medium",
            "interview_mode": "Technical",
            "previous_questions": [],
            "generated_question": {
                "question": "What is the difference between select_related and prefetch_related in Django ORM?",
                "expected_answer": (
                    "select_related performs SQL joins for foreign key and one-to-one relations, while "
                    "prefetch_related uses separate queries and joins results in Python for many-to-many "
                    "or reverse relations. A strong answer should mention when each is useful for reducing queries."
                ),
            },
            "final_question": None,
            "source": "openrouter_langgraph",
            "retry_count": 1,
            "max_retries": 3,
            "validation_error": "",
        }

        updated_state = validate_generated_question(state)

        self.assertIsNotNone(updated_state["final_question"])
        self.assertEqual(updated_state["validation_error"], "")

    def test_easy_mode_accepts_basic_real_interview_question(self):
        state = {
            "role": "Django Developer",
            "difficulty": "Easy",
            "interview_mode": "Technical",
            "previous_questions": [],
            "generated_question": {
                "question": "What is Django ORM used for?",
                "expected_answer": (
                    "Django ORM lets developers work with database tables using Python models instead "
                    "of writing raw SQL for every query. A strong beginner answer should mention models, "
                    "queries, and simple create, read, update, or delete operations."
                ),
            },
            "final_question": None,
            "source": "openrouter_langgraph",
            "retry_count": 1,
            "max_retries": 3,
            "validation_error": "",
        }

        updated_state = validate_generated_question(state)

        self.assertIsNotNone(updated_state["final_question"])
        self.assertEqual(updated_state["validation_error"], "")

    def test_easy_mode_rejects_advanced_question_for_retry(self):
        state = {
            "role": "Django Developer",
            "difficulty": "Easy",
            "interview_mode": "Technical",
            "previous_questions": [],
            "generated_question": {
                "question": "How would you optimize Django ORM queries in production?",
                "expected_answer": (
                    "A strong answer should discuss query inspection, select_related, prefetch_related, "
                    "indexes, caching, pagination, and measuring query performance in production."
                ),
            },
            "final_question": None,
            "source": "openrouter_langgraph",
            "retry_count": 1,
            "max_retries": 3,
            "validation_error": "",
        }

        updated_state = validate_generated_question(state)

        self.assertIsNone(updated_state["final_question"])
        self.assertIn("too advanced", updated_state["validation_error"])
        self.assertEqual(route_after_question_validation(updated_state), "retry")

    def test_technical_mode_rejects_hr_style_question(self):
        state = {
            "role": "Python Developer",
            "difficulty": "Easy",
            "interview_mode": "Technical",
            "previous_questions": [],
            "generated_question": {
                "question": "How do you stay consistent while learning Python Developer skills?",
                "expected_answer": (
                    "A strong answer should explain a routine, learning plan, project practice, "
                    "feedback, revision habits, and consistency while improving over time."
                ),
            },
            "final_question": None,
            "source": "openrouter_langgraph",
            "retry_count": 1,
            "max_retries": 3,
            "validation_error": "",
        }

        updated_state = validate_generated_question(state)

        self.assertIsNone(updated_state["final_question"])
        self.assertIn("not technical enough", updated_state["validation_error"])

    def test_long_question_is_rejected_for_retry(self):
        state = {
            "role": "Django Developer",
            "difficulty": "Hard",
            "interview_mode": "Technical",
            "previous_questions": [],
            "generated_question": {
                "question": (
                    "How would you design a complete Django authentication system with JWT refresh tokens, "
                    "permission checks, middleware, database sessions, rate limiting, audit logging, and deployment security?"
                ),
                "expected_answer": (
                    "A strong answer should discuss JWT access and refresh tokens, permission checks, "
                    "middleware responsibilities, secure storage, rate limiting, audit logs, deployment "
                    "configuration, and testing strategy."
                ),
            },
            "final_question": None,
            "source": "openrouter_langgraph",
            "retry_count": 1,
            "max_retries": 3,
            "validation_error": "",
        }

        updated_state = validate_generated_question(state)

        self.assertIsNone(updated_state["final_question"])
        self.assertIn("too long", updated_state["validation_error"])
        self.assertEqual(route_after_question_validation(updated_state), "retry")

    def test_multi_part_question_is_rejected_for_retry(self):
        state = {
            "role": "Django Developer",
            "difficulty": "Medium",
            "interview_mode": "Technical",
            "previous_questions": [],
            "generated_question": {
                "question": "What is a Django signal and how would you connect a receiver?",
                "expected_answer": (
                    "A strong answer should define Django signals, explain that they allow decoupled "
                    "applications to react to model or framework events, and mention receiver functions "
                    "connected with decorators or signal registration."
                ),
            },
            "final_question": None,
            "source": "openrouter_langgraph",
            "retry_count": 1,
            "max_retries": 3,
            "validation_error": "",
        }

        updated_state = validate_generated_question(state)

        self.assertIsNone(updated_state["final_question"])
        self.assertIn("multi-part", updated_state["validation_error"])
        self.assertEqual(route_after_question_validation(updated_state), "retry")

    def test_generate_question_requires_langgraph_and_openrouter(self):
        with patch.object(ai_service, "LANGGRAPH_AVAILABLE", False), patch.object(
            ai_service, "OPENROUTER_API_KEY", None
        ):
            with self.assertRaises(RuntimeError):
                ai_service.generate_question(
                    "Django Developer",
                    "Easy",
                    previous_questions=[],
                    interview_mode="Technical",
                )

    def test_generate_question_does_not_use_direct_openrouter_when_graph_fails(self):
        with patch.object(ai_service, "LANGGRAPH_AVAILABLE", True), patch.object(
            ai_service, "question_generation_graph"
        ) as graph, patch.object(ai_service, "OPENROUTER_API_KEY", "test-key"), patch.object(
            ai_service, "call_openrouter_api"
        ) as direct_api:
            graph.invoke.side_effect = RuntimeError("graph failed")

            with self.assertRaises(RuntimeError):
                ai_service.generate_question(
                    "Django Developer",
                    "Easy",
                    previous_questions=[],
                    interview_mode="Technical",
                )

        direct_api.assert_not_called()

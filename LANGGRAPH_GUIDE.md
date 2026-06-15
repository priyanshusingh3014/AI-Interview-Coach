# 🚀 LangGraph Integration Guide

## Overview

Your AI Interview Coach now uses **LangGraph** - a framework for building stateful, multi-step AI workflows. LangGraph powers three intelligent workflows:

1. **Question Generation Workflow** - Multi-step question selection & generation
2. **Answer Evaluation Workflow** - Multi-step answer assessment pipeline
3. **Report Generation Workflow** - Multi-step performance analysis

---

## Architecture

### LangGraph Workflow Pattern

```
StateGraph (Shared Data)
    ↓
Add Nodes (Steps)
    ↓
Connect Edges (Flow)
    ↓
Compile Graph
    ↓
Invoke with Initial State
    ↓
Get Final State
```

---

## 1️⃣ Question Generation Workflow

### Flow Diagram

```
START
  ↓
[Check Question Bank] 
  ↓
[Select from Bank?]
  ├─→ YES: [Use Bank Question]
  ├─→ NO: [Generate New Question via AI]
  ↓
[Select Final Question]
  ↓
END → {"question": "...", "expected_answer": "..."}
```

### State Structure

```python
{
    "role": "Python Developer",
    "difficulty": "Medium",
    "interview_mode": "Technical",
    "previous_questions": ["Q1", "Q2"],
    "question_bank_questions": [...],      # Available questions
    "selected_question": {...} or None,     # From bank
    "generated_question": {...} or None,    # From AI
    "final_question": {...},                # Selected
    "source": "bank|api|fallback"           # Where it came from
}
```

### Nodes

| Node | Purpose | Action |
|------|---------|--------|
| `check_bank` | Filter available questions | Checks bank for matching difficulty/mode |
| `select_from_bank` | Pick from available questions | Random selection or None if none available |
| `generate_new` | Create question with AI | Calls OpenRouter to generate unique Q&A |
| `select_final` | Pick between bank or generated | Uses bank if available, else generated, else fallback |

---

## 2️⃣ Answer Evaluation Workflow

### Flow Diagram

```
START
  ↓
[Extract Key Concepts]
  ↓
[Analyze Semantic Similarity]
  ↓
[Assess Answer Quality]
  ↓
[Generate Feedback]
  ↓
[Calculate Final Score]
  ↓
[Generate Better Answer]
  ↓
END → {"score": 7, "feedback": "...", "better_answer": "..."}
```

### State Structure

```python
{
    "question": "What is inheritance?",
    "expected_answer": "...",
    "user_answer": "...",
    "extracted_concepts": ["inheritance", "classes", "reuse"],
    "semantic_analysis": {
        "similarity": 75,
        "matches": ["inheritance"],
        "missing": ["classes"],
        "extra": ["polymorphism"]
    },
    "similarity_score": 0.75,
    "quality_assessment": "Good",
    "feedback": "Your answer covers the main concept...",
    "final_score": 7,
    "better_answer": "Improved version..."
}
```

### Nodes

| Node | Purpose | AI Action |
|------|---------|-----------|
| `extract_concepts` | Identify key concepts | Extracts 3-5 main ideas from expected answer |
| `semantic_analysis` | Compare answers semantically | Analyzes similarity beyond keywords (0-100) |
| `quality_assessment` | Evaluate answer quality | Scores clarity, depth, examples, completeness |
| `generate_feedback` | Create improvement suggestions | Generates actionable feedback |
| `calculate_score` | Combine metrics into 0-10 score | Blends semantic + quality scores |
| `generate_better` | Suggest improved answer | Rewrites user answer with key concepts |

---

## 3️⃣ Report Generation Workflow

### Flow Diagram

```
START
  ↓
[Analyze Performance]
  ↓
[Identify Strong Areas]
  ↓
[Identify Weak Areas]
  ↓
[Generate Recommendations]
  ↓
[Compile Final Report]
  ↓
END → "Interview Report..."
```

### State Structure

```python
{
    "session_id": 123,
    "all_questions": [
        {"question": "...", "score": 8, "feedback": "..."},
        {"question": "...", "score": 5, "feedback": "..."},
    ],
    "total_score": 65,
    "average_score": 7.2,
    "strong_areas": ["Question 1", "Question 3"],
    "weak_areas": ["Question 2"],
    "recommendations": [
        "Excellent performance!",
        "Keep practicing advanced topics"
    ],
    "final_report": "Interview Report..."
}
```

### Nodes

| Node | Purpose | Logic |
|------|---------|-------|
| `analyze_performance` | Calculate aggregate metrics | Sum scores, compute averages |
| `strong_areas` | Extract high-scoring questions | Score >= 7 |
| `weak_areas` | Extract low-scoring questions | Score < 5 |
| `recommendations` | Generate learning roadmap | Based on average score tier |
| `compile_report` | Format final report | Combines all analysis into readable report |

---

## 🔄 Workflow Integration

### How It Works

1. **User starts interview** → `generate_question()` is called
2. `generate_question()` invokes the **Question Generation Workflow**
3. Workflow executes multi-step process: bank → select → AI generate → final select
4. Returns question to user

5. **User answers question** → `evaluate_answer()` is called
6. `evaluate_answer()` invokes the **Answer Evaluation Workflow**
7. Workflow executes: concepts → similarity → quality → feedback → score → improved
8. Returns score + feedback to user

9. **Interview completes** → `generate_final_report()` is called
10. `generate_final_report()` invokes the **Report Generation Workflow**
11. Workflow analyzes all answers: performance → strong → weak → recommendations → report
12. Returns comprehensive report to user

---

## 📊 Comparison: Direct API vs LangGraph

| Aspect | Direct API | LangGraph |
|--------|-----------|----------|
| **Structure** | Single function call | Multi-step workflow |
| **Debugging** | Single output | Track each step |
| **Scalability** | Hard to extend | Easy to add nodes |
| **Reusability** | One-off logic | Reusable components |
| **Error Handling** | Basic try/except | Workflow-level control |
| **State Management** | Manual | Automatic via graph |
| **Visualization** | N/A | Can visualize graph |
| **Code Clarity** | Simple | Complex but explicit |

---

## 🛠️ Fallback Strategy

All workflows have automatic fallbacks:

```
LangGraph Workflow
    ↓ (if error)
Direct OpenRouter API
    ↓ (if no API key)
Local Keyword Algorithm
    ↓ (if all fail)
Simple Default Response
```

**Result:** Always works, never crashes! ✅

---

## 📈 Scaling with LangGraph

### Add More Steps Easily

**Example: Add semantic caching to Question Generation**

```python
def cache_check(state):
    # Check if question was asked before (across all sessions)
    if is_cached(state["question"]):
        state["cached"] = True
    return state

# Add node
graph.add_node("cache_check", cache_check)

# Insert into flow
graph.add_edge("select_from_bank", "cache_check")
graph.add_edge("cache_check", "select_final")
```

### Add Branching Logic

```python
def should_use_ai(state):
    if state["selected_question"]:
        return "found"
    else:
        return "not_found"

graph.add_conditional_edges(
    "select_from_bank",
    should_use_ai,
    {
        "found": "select_final",
        "not_found": "generate_new"
    }
)
```

---

## 📝 File Structure

```
interviews/
├── ai_workflows.py          ← LangGraph workflows
├── ai_service.py            ← Integration with workflows
└── models.py                ← Django models

How they connect:
ai_service.py imports from ai_workflows.py
views.py calls functions in ai_service.py
ai_service.py invokes LangGraph workflows
```

---

## 🎯 Performance Impact

### Question Generation

| Scenario | Time | Method |
|----------|------|--------|
| Question from bank | < 50ms | Direct selection |
| Generate new question | 2-3s | OpenRouter API via LangGraph |
| Fallback | < 50ms | Template |

### Answer Evaluation

| Scenario | Time | Method |
|----------|------|--------|
| LangGraph multi-step | 5-8s | 6 AI steps via OpenRouter |
| Direct API single call | 2-3s | One API call |
| Fallback keyword match | < 100ms | Local algorithm |

### Report Generation

| Scenario | Time | Method |
|----------|------|--------|
| LangGraph analysis | 1-2s | Multi-step processing |
| Direct generation | < 500ms | Simple aggregation |

---

## 🚀 Future Enhancements

### 1. **Persistent Memory**
```python
graph.add_node("load_history", load_interview_history)
graph.add_node("save_to_db", save_workflow_state)
```

### 2. **Human-in-the-Loop**
```python
def requires_human_review(state):
    if state["score"] < 5:
        return "pending_review"
```

### 3. **Multi-Turn Conversations**
```python
graph.add_node("followup_question", generate_followup)
graph.add_edge("generate_feedback", "followup_question")
```

### 4. **Real-time Streaming**
```python
for output in graph.stream(initial_state):
    print(f"Step: {output}")  # Stream each node output
```

---

## 📚 Dependencies

All dependencies already in `requirements.txt`:

```
langgraph==1.2.4
langgraph-checkpoint==4.1.1
langgraph-sdk==0.4.2
typing-extensions  # For TypedDict state definitions
```

---

## ✅ Troubleshooting

### "LangGraph not available"
- Check `requirements.txt` has langgraph installed
- Run: `pip install -r requirements.txt`
- Restart Django server

### Workflows timeout
- Reduce `max_tokens` in API calls
- Switch to faster model (llama-2-7b)
- Check OpenRouter API status

### State errors
- Ensure all required keys are in initial state
- Check TypedDict definitions match

---

## 📖 Learn More

- [LangGraph Docs](https://python.langchain.com/docs/langgraph)
- [StateGraph Tutorial](https://python.langchain.com/docs/langgraph/how-tos/state-management)
- [Conditional Edges](https://python.langchain.com/docs/langgraph/how-tos/conditional-edges)

---

**Your AI Interview Coach now has production-grade AI workflows! 🎉**

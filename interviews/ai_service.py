import random
import re


QUESTION_BANK = {
    "Python Developer": [
        {
            "question": "What is inheritance in Python?",
            "expected_answer": "Inheritance allows one class to acquire properties and methods from another class. It helps code reuse and supports parent-child relationships.",
        },
        {
            "question": "What is the difference between a list and a tuple in Python?",
            "expected_answer": "A list is mutable and can be changed after creation, while a tuple is immutable and cannot be changed after creation.",
        },
        {
            "question": "What is a decorator in Python?",
            "expected_answer": "A decorator is a function that wraps another function to extend or modify its behavior without changing the original function code.",
        },
        {
            "question": "What is the difference between shallow copy and deep copy?",
            "expected_answer": "A shallow copy copies the outer object but shares nested objects. A deep copy recursively copies nested objects too.",
        },
        {
            "question": "What are *args and **kwargs in Python?",
            "expected_answer": "*args accepts multiple positional arguments and **kwargs accepts multiple keyword arguments in a function.",
        },
        {
            "question": "What is exception handling in Python?",
            "expected_answer": "Exception handling manages runtime errors using try, except, else, and finally blocks so the program can continue safely.",
        },
        {
            "question": "What is the difference between break and continue?",
            "expected_answer": "break exits the loop completely, while continue skips the current iteration and moves to the next iteration.",
        },
        {
            "question": "What is a lambda function in Python?",
            "expected_answer": "A lambda function is a small anonymous function written with the lambda keyword, often used for short simple operations.",
        },
        {
            "question": "What is the difference between local and global variables?",
            "expected_answer": "A local variable is defined inside a function and used there. A global variable is defined outside functions and can be accessed across the module.",
        },
        {
            "question": "What is a Python module?",
            "expected_answer": "A module is a Python file containing code such as functions, classes, and variables that can be imported and reused.",
        },
        {
            "question": "What is list comprehension?",
            "expected_answer": "List comprehension is a concise way to create lists using an expression and optional conditions inside square brackets.",
        },
        {
            "question": "What is the use of the __init__ method?",
            "expected_answer": "__init__ is a constructor method that initializes object attributes when a class object is created.",
        },
    ],
    "Django Developer": [
        {
            "question": "What is Django ORM?",
            "expected_answer": "Django ORM is an Object Relational Mapper that maps Python models to database tables and allows CRUD operations using Python instead of raw SQL.",
        },
        {
            "question": "What are Django models?",
            "expected_answer": "Django models are Python classes that define database structure. Model fields map to database table columns.",
        },
        {
            "question": "What is the difference between function-based views and class-based views?",
            "expected_answer": "Function-based views are simple Python functions. Class-based views use classes and methods, which improves reuse and organization.",
        },
        {
            "question": "What is the purpose of urls.py in Django?",
            "expected_answer": "urls.py maps URL patterns to views so Django knows which view should handle each request.",
        },
        {
            "question": "What are Django templates?",
            "expected_answer": "Django templates are HTML files that can display dynamic data using template variables, tags, filters, and inheritance.",
        },
        {
            "question": "What is the use of migrations in Django?",
            "expected_answer": "Migrations track model changes and apply those changes to the database schema in a controlled way.",
        },
        {
            "question": "What is CSRF protection in Django?",
            "expected_answer": "CSRF protection prevents cross-site request forgery by validating a secure token in unsafe requests like POST forms.",
        },
        {
            "question": "What is the difference between GET and POST requests?",
            "expected_answer": "GET requests retrieve data and usually send parameters in the URL. POST requests submit data in the request body.",
        },
        {
            "question": "What is Django admin used for?",
            "expected_answer": "Django admin is a built-in interface for managing application data, users, and model records.",
        },
        {
            "question": "What is a QuerySet in Django?",
            "expected_answer": "A QuerySet is a collection of database queries that can filter, order, create, update, or delete model records.",
        },
        {
            "question": "What is the difference between select_related and prefetch_related?",
            "expected_answer": "select_related uses SQL joins for foreign key relations. prefetch_related performs separate queries for many-to-many or reverse relations.",
        },
        {
            "question": "What is Django REST Framework used for?",
            "expected_answer": "Django REST Framework is used to build APIs with serializers, API views, authentication, permissions, and JSON responses.",
        },
    ],
    "Full Stack Developer": [
        {
            "question": "What is a REST API?",
            "expected_answer": "A REST API is an interface that uses HTTP methods like GET, POST, PUT, and DELETE to exchange resources between client and server.",
        },
        {
            "question": "How does the frontend communicate with the backend?",
            "expected_answer": "The frontend sends HTTP requests using fetch, Axios, or forms, and the backend returns responses such as HTML or JSON.",
        },
        {
            "question": "What is authentication?",
            "expected_answer": "Authentication verifies who a user is using credentials, sessions, or tokens.",
        },
        {
            "question": "What is authorization?",
            "expected_answer": "Authorization checks what an authenticated user is allowed to access or perform.",
        },
        {
            "question": "What is the difference between HTML, CSS, and JavaScript?",
            "expected_answer": "HTML structures content, CSS styles the content, and JavaScript adds behavior and interactivity.",
        },
        {
            "question": "What is responsive design?",
            "expected_answer": "Responsive design makes a website adapt to different screen sizes using flexible layouts, media queries, and scalable elements.",
        },
        {
            "question": "What is a database index?",
            "expected_answer": "A database index improves query speed by creating a faster lookup structure for selected columns.",
        },
        {
            "question": "What is the difference between SQL and NoSQL databases?",
            "expected_answer": "SQL databases use structured tables and schemas, while NoSQL databases use flexible data models such as documents or key-value pairs.",
        },
        {
            "question": "What is CORS?",
            "expected_answer": "CORS is a browser security feature that controls whether a frontend from one origin can access resources from another origin.",
        },
        {
            "question": "What is deployment?",
            "expected_answer": "Deployment is the process of making an application available to users on a server or hosting platform.",
        },
        {
            "question": "What is version control?",
            "expected_answer": "Version control tracks code changes over time and helps developers collaborate using tools like Git.",
        },
        {
            "question": "What is the difference between session authentication and token authentication?",
            "expected_answer": "Session authentication stores login state on the server, while token authentication sends a token with requests to prove identity.",
        },
    ],
    "Data Analyst": [
        {
            "question": "What is data cleaning?",
            "expected_answer": "Data cleaning fixes or removes missing, duplicate, incorrect, or inconsistent data before analysis.",
        },
        {
            "question": "What is the difference between WHERE and HAVING in SQL?",
            "expected_answer": "WHERE filters rows before grouping. HAVING filters grouped results after GROUP BY and aggregate functions.",
        },
        {
            "question": "Why is data visualization important?",
            "expected_answer": "Data visualization converts data into charts or graphs so patterns, trends, and insights are easier to understand.",
        },
        {
            "question": "What is a primary key?",
            "expected_answer": "A primary key uniquely identifies each row in a database table and cannot be duplicate or null.",
        },
        {
            "question": "What is a foreign key?",
            "expected_answer": "A foreign key links one table to another table by referencing the primary key of the related table.",
        },
        {
            "question": "What is the difference between inner join and left join?",
            "expected_answer": "An inner join returns matching rows from both tables. A left join returns all rows from the left table and matching rows from the right table.",
        },
        {
            "question": "What is mean, median, and mode?",
            "expected_answer": "Mean is the average, median is the middle value, and mode is the most frequently occurring value.",
        },
        {
            "question": "What is an outlier?",
            "expected_answer": "An outlier is a value that is very different from most other values in a dataset and may affect analysis.",
        },
        {
            "question": "What is data aggregation?",
            "expected_answer": "Data aggregation summarizes data using operations such as count, sum, average, minimum, and maximum.",
        },
        {
            "question": "What is the purpose of GROUP BY in SQL?",
            "expected_answer": "GROUP BY groups rows with the same values so aggregate functions can calculate summaries for each group.",
        },
        {
            "question": "What is correlation?",
            "expected_answer": "Correlation measures the relationship between two variables and shows whether they move together positively, negatively, or not at all.",
        },
        {
            "question": "What is a dashboard in data analysis?",
            "expected_answer": "A dashboard is a visual report that shows key metrics, charts, and insights in one place for quick decision making.",
        },
    ],
}

GENERIC_ROLE_QUESTION_TEMPLATES = [
    (
        "What are the main responsibilities of a {role}?",
        "A strong answer should explain the core responsibilities of the role, mention collaboration, technical skills, problem solving, and how the role contributes to a project.",
    ),
    (
        "Which tools or technologies are commonly used by a {role}?",
        "A strong answer should name relevant tools, explain why they are used, and connect them to real project work.",
    ),
    (
        "Explain one important concept every {role} should understand.",
        "A strong answer should define the concept clearly, explain its purpose, and include a practical example.",
    ),
    (
        "How would you approach debugging a problem as a {role}?",
        "A strong answer should describe checking symptoms, reproducing the issue, reading logs or evidence, isolating the cause, testing the fix, and documenting the result.",
    ),
    (
        "How do you make sure your work is reliable as a {role}?",
        "A strong answer should mention testing, reviews, documentation, validation, monitoring, and clear communication.",
    ),
    (
        "Describe a project you would build to improve your skills as a {role}.",
        "A strong answer should describe a realistic project, the features it would include, the tools used, and what skills it would demonstrate.",
    ),
    (
        "What is one common mistake beginners make in the {role} role?",
        "A strong answer should identify a realistic mistake, explain why it causes problems, and describe how to avoid it.",
    ),
    (
        "How would you explain a technical decision to a non-technical person as a {role}?",
        "A strong answer should use simple language, connect the decision to business or user impact, and avoid unnecessary jargon.",
    ),
    (
        "What performance or quality factors should a {role} consider?",
        "A strong answer should discuss speed, reliability, maintainability, security, usability, and measurable quality checks.",
    ),
    (
        "How do you keep learning and improving as a {role}?",
        "A strong answer should mention practice projects, documentation, code reviews, tutorials, community learning, and consistent revision.",
    ),
    (
        "How would you handle feedback or code review comments as a {role}?",
        "A strong answer should show openness, understanding the feedback, asking clarifying questions, making improvements, and learning from the review.",
    ),
    (
        "What makes someone job-ready for a {role} position?",
        "A strong answer should mention core technical knowledge, practical projects, communication, problem solving, interview preparation, and portfolio proof.",
    ),
]

ROLE_PROFILES = {
    "Python Developer": {
        "concepts": ["OOP", "list comprehension", "decorators", "exception handling", "generators", "modules", "virtual environments", "file handling"],
        "tools": ["Python", "pip", "venv", "pytest"],
        "project": "a command-line utility or backend script",
        "quality": "readability, error handling, reusable functions, and tests",
    },
    "Django Developer": {
        "concepts": ["Django ORM", "models", "views", "templates", "migrations", "authentication", "middleware", "Django REST Framework"],
        "tools": ["Django", "SQLite or PostgreSQL", "Django admin", "DRF"],
        "project": "a database-backed web application",
        "quality": "secure forms, clean models, optimized queries, and maintainable views",
    },
    "Full Stack Developer": {
        "concepts": ["REST APIs", "authentication", "authorization", "responsive UI", "database design", "CORS", "deployment", "state management"],
        "tools": ["HTML", "CSS", "JavaScript", "Django or Node.js"],
        "project": "a full-stack CRUD application",
        "quality": "frontend usability, backend validation, API reliability, and deployment readiness",
    },
    "Data Analyst": {
        "concepts": ["data cleaning", "SQL joins", "GROUP BY", "visualization", "correlation", "outliers", "dashboards", "business metrics"],
        "tools": ["SQL", "Excel", "Power BI", "Python pandas"],
        "project": "a sales or customer analytics dashboard",
        "quality": "clean data, correct calculations, readable charts, and actionable insights",
    },
    "Frontend Developer": {
        "concepts": ["semantic HTML", "CSS Flexbox and Grid", "DOM manipulation", "responsive design", "accessibility", "web performance", "API integration", "browser storage"],
        "tools": ["HTML", "CSS", "JavaScript", "browser DevTools"],
        "project": "a responsive landing page or dashboard",
        "quality": "accessibility, performance, responsiveness, and cross-browser behavior",
    },
    "Backend Developer": {
        "concepts": ["REST API design", "authentication", "database schema design", "caching", "logging", "input validation", "background jobs", "deployment"],
        "tools": ["Python or Node.js", "PostgreSQL", "Redis", "Git"],
        "project": "a secure API service",
        "quality": "validation, security, scalability, database performance, and error handling",
    },
    "Java Developer": {
        "concepts": ["OOP", "JVM", "collections", "exception handling", "streams", "multithreading", "Spring Boot", "JPA"],
        "tools": ["Java", "Maven", "Spring Boot", "JUnit"],
        "project": "a Spring Boot REST API",
        "quality": "clean classes, exception handling, testing, and database integration",
    },
    "JavaScript Developer": {
        "concepts": ["closures", "promises", "async await", "event loop", "DOM events", "ES6 modules", "fetch API", "prototypes"],
        "tools": ["JavaScript", "npm", "browser DevTools", "Jest"],
        "project": "an interactive browser application",
        "quality": "clear asynchronous code, reusable functions, error handling, and UI responsiveness",
    },
    "React Developer": {
        "concepts": ["components", "props and state", "hooks", "useEffect dependencies", "virtual DOM", "routing", "context", "controlled forms"],
        "tools": ["React", "Vite", "React Router", "DevTools"],
        "project": "a React dashboard or interview practice UI",
        "quality": "component reuse, state clarity, accessibility, and rendering performance",
    },
    "Node.js Developer": {
        "concepts": ["event loop", "Express middleware", "REST routes", "async I/O", "JWT authentication", "validation", "error handling", "npm packages"],
        "tools": ["Node.js", "Express", "MongoDB or PostgreSQL", "Postman"],
        "project": "an Express API with authentication",
        "quality": "non-blocking code, route structure, secure validation, and API error responses",
    },
    "MERN Stack Developer": {
        "concepts": ["MongoDB schema design", "Express routes", "React state", "Node APIs", "JWT auth", "REST communication", "deployment", "frontend-backend integration"],
        "tools": ["MongoDB", "Express", "React", "Node.js"],
        "project": "a MERN task manager or job portal",
        "quality": "API consistency, state management, secure auth, and complete CRUD flow",
    },
    "Machine Learning Engineer": {
        "concepts": ["supervised learning", "train-test split", "feature engineering", "overfitting", "model evaluation", "pipelines", "model deployment", "data preprocessing"],
        "tools": ["Python", "scikit-learn", "pandas", "MLflow"],
        "project": "a prediction model with a repeatable training pipeline",
        "quality": "clean data, reproducible experiments, reliable metrics, and deployable models",
    },
    "AI Engineer": {
        "concepts": ["LLM prompts", "embeddings", "RAG", "agents", "model evaluation", "AI safety", "vector databases", "API integration"],
        "tools": ["LangChain", "LangGraph", "OpenRouter or Ollama", "FAISS"],
        "project": "an AI assistant with retrieval and evaluation",
        "quality": "grounded responses, prompt quality, evaluation, latency, and safe output",
    },
    "Data Scientist": {
        "concepts": ["EDA", "hypothesis testing", "feature engineering", "regression", "classification", "model metrics", "data leakage", "storytelling"],
        "tools": ["Python", "pandas", "scikit-learn", "Jupyter"],
        "project": "an end-to-end data science case study",
        "quality": "valid assumptions, correct metrics, reproducible notebooks, and clear business insights",
    },
    "SQL Developer": {
        "concepts": ["joins", "indexes", "normalization", "CTEs", "window functions", "stored procedures", "query optimization", "transactions"],
        "tools": ["SQL", "PostgreSQL", "MySQL", "query planners"],
        "project": "a reporting database with optimized queries",
        "quality": "correct relationships, efficient queries, data integrity, and readable SQL",
    },
    "DevOps Engineer": {
        "concepts": ["CI/CD", "Docker", "containers", "monitoring", "infrastructure as code", "Linux", "environment variables", "rollback strategy"],
        "tools": ["Docker", "GitHub Actions", "Linux", "Nginx"],
        "project": "a deployment pipeline for a web application",
        "quality": "automation, repeatability, monitoring, secure configuration, and rollback readiness",
    },
    "Cloud Engineer": {
        "concepts": ["IAM", "compute services", "storage services", "networking", "autoscaling", "load balancing", "cost optimization", "cloud security"],
        "tools": ["AWS or Azure", "Linux", "Terraform", "monitoring tools"],
        "project": "a scalable cloud-hosted web app",
        "quality": "security, availability, cost control, monitoring, and reliable networking",
    },
    "Cybersecurity Analyst": {
        "concepts": ["CIA triad", "phishing", "vulnerability scanning", "SIEM logs", "incident response", "least privilege", "encryption", "OWASP risks"],
        "tools": ["SIEM", "Nmap", "Wireshark", "Burp Suite"],
        "project": "a security monitoring and incident response workflow",
        "quality": "risk awareness, evidence collection, clear escalation, and preventive controls",
    },
    "Software Tester": {
        "concepts": ["test cases", "bug reports", "regression testing", "boundary testing", "STLC", "manual testing", "API testing", "defect severity"],
        "tools": ["Excel or test management tools", "Postman", "browser DevTools", "Jira"],
        "project": "a test plan for a web application",
        "quality": "clear test coverage, reproducible defects, priority, and acceptance criteria",
    },
    "QA Automation Engineer": {
        "concepts": ["Selenium", "Playwright", "test automation pyramid", "locators", "waits", "CI test runs", "flaky tests", "page object model"],
        "tools": ["Selenium or Playwright", "Python or Java", "pytest", "GitHub Actions"],
        "project": "an automated regression suite for a web app",
        "quality": "stable selectors, maintainable tests, CI feedback, and useful assertions",
    },
    "Mobile App Developer": {
        "concepts": ["app lifecycle", "API integration", "local storage", "push notifications", "mobile performance", "responsive UI", "app deployment", "offline support"],
        "tools": ["Flutter or React Native", "REST APIs", "Firebase", "Git"],
        "project": "a mobile app that syncs with a backend API",
        "quality": "smooth UI, offline handling, API reliability, and app store readiness",
    },
    "Android Developer": {
        "concepts": ["activities and fragments", "intents", "Android lifecycle", "RecyclerView", "Room database", "Retrofit", "permissions", "Material UI"],
        "tools": ["Android Studio", "Kotlin or Java", "Gradle", "Firebase"],
        "project": "an Android app with API and local database support",
        "quality": "lifecycle safety, permissions, responsive layouts, and reliable data handling",
    },
    "UI UX Designer": {
        "concepts": ["user research", "wireframes", "prototypes", "information architecture", "usability testing", "accessibility", "design systems", "user flows"],
        "tools": ["Figma", "FigJam", "design systems", "prototyping tools"],
        "project": "a redesigned onboarding or dashboard flow",
        "quality": "user clarity, consistency, accessibility, and validated interaction decisions",
    },
    "Business Analyst": {
        "concepts": ["requirements gathering", "stakeholders", "user stories", "acceptance criteria", "process mapping", "gap analysis", "BRD", "prioritization"],
        "tools": ["Excel", "Jira", "Confluence", "draw.io"],
        "project": "a requirements document for a business workflow",
        "quality": "clear scope, traceable requirements, stakeholder alignment, and measurable acceptance criteria",
    },
    "Product Manager": {
        "concepts": ["product roadmap", "user needs", "MVP", "metrics", "prioritization", "go-to-market", "stakeholder alignment", "trade-offs"],
        "tools": ["Jira", "analytics dashboards", "roadmap tools", "Figma"],
        "project": "a product feature from discovery to launch",
        "quality": "user value, prioritization, measurable outcomes, and cross-functional communication",
    },
}


def _generic_role_questions(role):
    return [
        {
            "question": question.format(role=role),
            "expected_answer": answer,
        }
        for question, answer in GENERIC_ROLE_QUESTION_TEMPLATES
    ]


DIFFICULTY_ALIASES = {
    "Moderate": "Medium",
}


def _canonical_difficulty(difficulty):
    return DIFFICULTY_ALIASES.get(difficulty, difficulty)


def _difficulty_label(difficulty):
    return "Moderate" if _canonical_difficulty(difficulty) == "Medium" else difficulty


def _profile_role_questions(role):
    profile = ROLE_PROFILES.get(role)
    if not profile:
        return []

    concepts = profile["concepts"]
    tools = profile["tools"]
    project = profile["project"]
    quality = profile["quality"]

    def item(difficulty, mode, question, expected_answer):
        return {
            "difficulty": difficulty,
            "mode": mode,
            "question": question,
            "expected_answer": expected_answer,
        }

    questions = []

    for concept in concepts:
        questions.append(item("Easy", "Technical", f"What is {concept}, and where is it used in {role} work?", f"A strong answer should define {concept}, explain its purpose for a {role}, and include one simple real project example."))
        questions.append(item("Medium", "Technical", f"How would you use {concept} while building {project}?", f"A strong answer should explain where {concept} fits in {project}, why it helps, implementation steps, and one risk or limitation."))
        questions.append(item("Hard", "Technical", f"How would you design a production-ready solution for {project} using {concept}?", f"A strong answer should cover architecture, data or control flow, edge cases, security or reliability concerns, testing, and how success would be measured."))

    for index, concept in enumerate(concepts):
        next_concept = concepts[(index + 1) % len(concepts)]
        questions.append(item("Medium", "Technical", f"What is the difference between {concept} and {next_concept} for a {role}?", f"A strong answer should compare purpose, use cases, trade-offs, and give a practical example for both {concept} and {next_concept}."))
        questions.append(item("Hard", "Technical", f"What trade-offs would you consider when choosing between {concept} and {next_concept} in {project}?", "A strong answer should compare complexity, maintainability, performance, team skill, cost, user impact, and project requirements."))

    for tool in tools:
        questions.append(item("Easy", "Technical", f"What is {tool} used for in a {role} workflow?", f"A strong answer should explain the purpose of {tool}, when a {role} would use it, and how it supports real project work."))
        questions.append(item("Medium", "Technical", f"How would you use {tool} with {concepts[0]} in a real project?", f"A strong answer should connect {tool} with {concepts[0]}, explain the workflow, and mention validation or testing."))
        questions.append(item("Hard", "Technical", f"How would you troubleshoot a serious issue in {project} if {tool} was involved?", "A strong answer should mention logs, reproduction, recent changes, dependency checks, rollback planning, root-cause analysis, and prevention."))

    questions.extend([
        item("Easy", "Technical", f"Which core skills should every fresher {role} know before an interview?", f"A strong answer should mention the most important concepts, tools such as {', '.join(tools)}, practical projects, and communication basics."),
        item("Medium", "Technical", f"What quality factors matter most in {project}?", f"A strong answer should discuss {quality}, how to measure quality, and how to improve it during development."),
        item("Hard", "Technical", f"How would you improve performance, security, and reliability in {project}?", "A strong answer should identify bottlenecks, security risks, testing strategy, monitoring, rollback planning, and measurable improvements."),
    ])

    for concept in concepts:
        questions.append(item("Easy", "Scenario", f"A teammate is confused about {concept}. How would you explain it simply?", f"A strong answer should define {concept} in simple words, show a small example, and check whether the teammate understood it."))
        questions.append(item("Medium", "Scenario", f"A bug appears in {project} related to {concept}. How would you debug it?", "A strong answer should mention reproducing the bug, reading evidence, isolating the cause, testing a fix, and documenting the result."))
        questions.append(item("Hard", "Scenario", f"A production issue happens in {project} because of {concept}. What is your incident response plan?", "A strong answer should cover impact assessment, logs, rollback or mitigation, root-cause analysis, communication, tests, and prevention steps."))

    questions.extend([
        item("Easy", "Scenario", f"You are assigned to build {project}. What first steps would you take?", "A strong answer should mention requirements, core features, tools, milestones, testing, and keeping the first version realistic."),
        item("Easy", "Scenario", f"A user reports a problem in {project}. What details would you collect first?", "A strong answer should mention steps to reproduce, expected behavior, actual behavior, screenshots or logs, environment, and recent changes."),
        item("Medium", "Scenario", f"Your {project} is slow during normal use. How would you investigate it?", "A strong answer should mention measuring performance, finding bottlenecks, optimizing the right area, testing again, and monitoring the result."),
        item("Medium", "Scenario", f"How would you explain a technical decision in {project} to a non-technical stakeholder?", "A strong answer should connect the decision to user value, risk, cost, timeline, and business impact without heavy jargon."),
        item("Hard", "Scenario", f"How would you handle conflicting requirements while working on {project}?", "A strong answer should clarify priorities, compare trade-offs, document decisions, and align the team around the most important outcome."),
        item("Hard", "Scenario", f"How would you make {project} easier for another developer to maintain?", "A strong answer should mention clean structure, naming, documentation, tests, reusable modules, and review habits."),
    ])

    hr_questions = {
        "Easy": [
            (f"Tell me about yourself for a {role} interview.", f"A strong answer should briefly cover education, skills related to {role}, projects, strengths, and why the candidate is interested in the role."),
            (f"Why do you want to become a {role}?", f"A strong answer should connect interest, learning, projects, role responsibilities, and long-term growth."),
            (f"What are your strengths for a {role} position?", "A strong answer should mention relevant strengths, evidence from projects, and how those strengths help the team."),
            (f"What is one weakness you are improving before becoming job-ready as a {role}?", "A strong answer should be honest, not harmful, and include clear steps being taken to improve."),
            (f"Which project best shows your interest in the {role} role?", "A strong answer should explain the project goal, tools used, personal contribution, and what was learned."),
            (f"How do you stay consistent while learning {role} skills?", "A strong answer should mention a routine, practice projects, documentation, revision, and feedback."),
            (f"What motivates you to work in this field as a fresher {role}?", "A strong answer should connect curiosity, problem solving, learning, and real value created by the role."),
            (f"How would your friends or teachers describe your working style?", "A strong answer should mention positive traits and give a short real example."),
            (f"What do you know about the responsibilities of a {role}?", "A strong answer should describe everyday responsibilities, collaboration, tools, and project outcomes."),
            (f"Why should we consider you for an entry-level {role} opportunity?", "A strong answer should combine learning attitude, projects, basics, communication, and readiness to improve."),
        ],
        "Medium": [
            (f"Describe a project where you used skills related to {role}.", "A strong answer should explain the project goal, personal contribution, tools used, challenges, and final result."),
            (f"How do you handle feedback or corrections as a {role}?", "A strong answer should show openness, asking clarifying questions, applying feedback, and learning from it."),
            (f"How would you explain {concepts[1]} to an interviewer if you forgot the exact definition?", "A strong answer should stay calm, explain the known parts, use an example, and avoid pretending to know what is unclear."),
            (f"Tell me about a time you solved a difficult problem while learning {role} skills.", "A strong answer should describe the situation, action taken, result, and learning."),
            (f"How do you prioritize tasks when building {project}?", "A strong answer should mention requirements, user impact, dependencies, effort, deadlines, and communication."),
            (f"How do you keep improving after a weak interview answer?", "A strong answer should mention reviewing feedback, rewriting the answer, revising the topic, and practicing again."),
            (f"How would you communicate a delay or blocker during {project}?", "A strong answer should mention early communication, evidence, possible options, and asking for help when needed."),
            (f"What kind of team environment helps you perform well as a {role}?", "A strong answer should mention collaboration, clear expectations, feedback, ownership, and learning."),
            (f"How would you balance speed and quality as a junior {role}?", f"A strong answer should mention basics first, testing, asking questions, managing scope, and protecting {quality}."),
            (f"How do you prepare before a technical interview for a {role} role?", "A strong answer should mention revising concepts, practicing projects, mock interviews, common questions, and clear examples."),
        ],
        "Hard": [
            (f"Why should we hire you for a {role} fresher position over other candidates?", "A strong answer should combine role knowledge, projects, learning attitude, communication, and readiness to contribute."),
            (f"What makes someone truly job-ready for a {role} position?", f"A strong answer should mention core concepts, practical projects like {project}, communication, debugging, testing, and continuous learning."),
            (f"Tell me about a failure or mistake while working on {project} or a similar project. What did you learn?", "A strong answer should take ownership, explain the impact, describe the correction, and show learning."),
            (f"If your manager disagrees with your technical decision in {project}, how would you respond?", "A strong answer should show respect, explain reasoning with evidence, listen to concerns, and align with the best outcome."),
            (f"How would you prove your {role} skills if you do not have professional experience?", "A strong answer should mention portfolio projects, GitHub, clear explanations, internships, certifications, and measurable practice."),
            (f"Where do you see yourself growing as a {role} in the next two years?", "A strong answer should show realistic growth, deeper fundamentals, projects, teamwork, and contribution."),
            (f"How would you handle pressure during a live interview or technical discussion?", "A strong answer should mention staying calm, clarifying the question, thinking aloud, structuring the answer, and accepting gaps honestly."),
            (f"What would you do in your first 30 days after joining as a {role}?", "A strong answer should mention understanding the product, codebase or process, team standards, small contributions, and feedback loops."),
            (f"How would you convince an interviewer that you can learn fast in a {role} job?", "A strong answer should use evidence from projects, examples of self-learning, feedback, and completed improvements."),
            (f"What is the toughest trade-off you have faced while learning or building projects for {role}?", "A strong answer should describe the trade-off, options considered, decision, result, and learning."),
        ],
    }

    for difficulty, entries in hr_questions.items():
        for question, expected_answer in entries:
            questions.append(item(difficulty, "HR", question, expected_answer))

    return questions


def _normalize_question(text):
    return re.sub(r"\s+", " ", text.strip().lower())


def _questions_for_role(role):
    questions = [
        {**item, "mode": item.get("mode", "Technical")}
        for item in QUESTION_BANK.get(role, [])
    ]
    existing = {_normalize_question(item["question"]) for item in questions}

    for item in _profile_role_questions(role):
        key = _normalize_question(item["question"])
        if key not in existing:
            questions.append(item)
            existing.add(key)

    return questions or [
        {**item, "mode": item.get("mode", "Technical")}
        for item in _generic_role_questions(role)
    ]


def generate_question(role, difficulty, previous_questions=None, interview_mode=None):
    interview_mode = interview_mode or "Technical"
    difficulty = _canonical_difficulty(difficulty)
    previous_questions = {_normalize_question(question) for question in (previous_questions or [])}
    questions = _questions_for_role(role)
    available = [
        item for item in questions
        if _normalize_question(item["question"]) not in previous_questions
    ]

    matching_mode = [
        item for item in available
        if item.get("mode") == interview_mode
    ]
    available = matching_mode or available

    matching_difficulty = [
        item for item in available
        if _canonical_difficulty(item.get("difficulty")) == difficulty
    ]
    available = matching_difficulty or available

    if available:
        selected = random.choice(available)
        return {
            "question": selected["question"],
            "expected_answer": selected["expected_answer"],
        }

    # This fallback only runs if a session somehow asks for more questions than
    # the role bank contains. It still creates a unique question text.
    number = len(previous_questions) + 1
    fallback_question = f"{_difficulty_label(difficulty)} {interview_mode} question {number}: Explain one important {role} concept you recently learned and how you would use it in a real interview answer."
    return {
        "question": fallback_question,
        "expected_answer": "A strong answer should name the concept, define it clearly, explain where it is used, and include a practical example from a project.",
    }


def _words(text):
    return set(re.findall(r"[a-zA-Z0-9_+#]+", text.lower()))


def evaluate_answer(question, expected_answer, user_answer):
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
    questions = session.questions.all()
    avg = session.average_score()
    difficulty_label = session.get_difficulty_display()

    weak_questions = [q.question for q in questions if q.score < 7]
    strong_questions = [q.question for q in questions if q.score >= 7]

    report = f"""
Interview Report

Role: {session.role}
Interview Mode: {session.interview_mode}
Difficulty: {difficulty_label}
Total Questions: {questions.count()}
Average Score: {avg}/10

Strong Areas:
{chr(10).join('- ' + q for q in strong_questions) or '- Needs more practice'}

Weak Areas:
{chr(10).join('- ' + q for q in weak_questions) or '- No major weak areas'}

Suggested Roadmap:
1. Revise basic concepts of {session.role}
2. Practice explaining answers with examples
3. Build small projects related to this role
4. Practice mock interviews regularly
"""
    return report

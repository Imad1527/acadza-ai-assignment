Acadza AI Intern Assignment — AI Recommendation System
Overview

This project implements an AI-powered recommendation system for Acadza, an EdTech platform focused on JEE and NEET preparation. The objective of this assignment was to analyze student performance across multiple sessions and recommend the next optimal learning steps using Dynamic Optimized Study Tasks (DOSTs).

The system processes student performance data, identifies weaknesses and strengths, and generates step-by-step personalized learning recommendations. The project also includes a debugging task, leaderboard ranking, question lookup system, and sample outputs for all students.

The entire system is implemented using FastAPI and follows a modular architecture for scalability and maintainability.

Architecture Overview

The project is structured into modular components:

src/
  loader.py
  analyzer.py
  recommender.py
  generator.py
  question_service.py
  leaderboard.py

api/
  main.py

sample_outputs/
debug/
data/

Each module handles a specific responsibility:

loader.py — Loads datasets
analyzer.py — Student performance analysis
recommender.py — Recommendation engine
generator.py — DOST generation logic
question_service.py — Question lookup
leaderboard.py — Student ranking

This modular architecture ensures maintainability and extensibility.

Approach
1. Student Analysis

The first step was analyzing student performance across sessions. Each student's attempts were processed to extract:

Average score
Chapter-wise performance
Weak chapters
Strong chapters
Performance trends

The analyze_student() function aggregates marks and computes chapter-level averages. Weak chapters were identified using threshold-based filtering, while strong chapters were identified using higher score thresholds.

This analysis forms the foundation for recommendation generation.

2. Recommendation Strategy

The recommendation engine generates a step-by-step plan using DOSTs.

The recommendation flow:

Step 1 — Revision

Weak chapters are identified first and revision tasks are recommended.

This ensures students revisit fundamental concepts before practicing.

Step 2 — Practice Assignment

Targeted questions are generated from weak chapters.

This step strengthens conceptual understanding.

Step 3 — Speed Race

Speed-based questions are recommended to improve time management.

This ensures performance improvement under exam conditions.

This step-by-step recommendation structure mimics real adaptive learning systems.

3. Handling Messy Marks Data

One of the major challenges in this assignment was inconsistent marks formats:

Examples:

"68/100"
"28"
"+52 -12"
"34/75 (45.3%)"
72

To handle this, I implemented a normalization function using regex extraction. The function extracts numeric values and converts them into standardized numeric scores.

This approach ensures consistent scoring across different formats and prevents data inconsistencies.

Assumptions made:

First numeric value represents primary score
Negative marks are ignored for simplicity
Missing marks default to zero

This normalization was essential for accurate analysis.

4. Question Recommendation Strategy

Questions were selected based on:

Weak topics
Difficulty level
DOST type
Randomization for diversity

This ensured balanced recommendations and avoided repetition.

Additionally, the system supports:

Practice Test
Practice Assignment
Speed Race
Picking Power
Revision Planner
Leaderboard Strategy

A leaderboard system ranks students based on:

Average score
Weak chapter penalty

Formula:

score = average_score - (weak_chapters * 2)

This approach ensures:

High-performing students rank higher
Students with weaknesses rank lower

The leaderboard also displays:

Strengths
Weaknesses
Overall score
Debug Task

The debugging task involved fixing a recommender system using cosine similarity.

Bug Identified

The bug was in the recommendation logic:

student_profile = student_matrix[student_idx] - cohort_baseline
student_profile = cohort_baseline / norm

The second line overwrote the student profile, causing all students to receive similar recommendations.

Fix

Correct implementation:

student_profile = student_matrix[student_idx] - cohort_baseline
student_profile = student_profile / norm

This fix ensures student-specific recommendations.

Debug Process

Initially, the code appeared correct since it ran without errors. However, I noticed similar recommendations across students, which indicated a logical flaw. After analyzing the vector normalization step, I identified the incorrect variable assignment.

I corrected the normalization step and verified that recommendations differed for each student.

Sample Outputs

Sample outputs were generated for all 10 students:

sample_outputs/
STU_001.json
STU_002.json
...
STU_010.json

Each file includes:

Student analysis
Step-by-step recommendations
API Endpoints
POST /analyze/{student_id}

Returns:

Weak chapters
Strong chapters
Performance metrics
POST /recommend/{student_id}

Returns:

Step-by-step DOST plan
Question IDs
Reasoning
GET /question/{question_id}

Returns:

Question details
Topic
Difficulty
GET /leaderboard

Returns:

Ranked students
Score
Strengths
Weaknesses
Improvements (Future Work)

Given more time, I would improve:

1. Advanced Recommendation Logic

Use machine learning models instead of rule-based recommendations.

2. Time-based Performance Analysis

Incorporate:

Slowest question analysis
Time per topic
3. Difficulty Adaptation

Dynamic difficulty adjustment based on performance.

4. Learning Path Optimization

Multi-day adaptive learning paths.

5. UI Dashboard

Frontend visualization for:

Weak topics
Trends
Recommendations
Tech Stack
Python
FastAPI
NumPy
Scikit-learn
JSON
Running the Project

Install dependencies:

pip install -r requirements.txt

Run server:

uvicorn api.main:app --reload

Open:

http://127.0.0.1:8000/docs
Conclusion

This project implements a complete adaptive learning recommendation system. It analyzes student performance, identifies weaknesses, and generates structured learning plans using DOSTs. The system is modular, scalable, and designed for real-world EdTech applications.

The final solution includes analysis, recommendation engine, leaderboard, debugging solution, and sample outputs for all students.

This project demonstrates strong skills in:

Data analysis
Recommendation systems
FastAPI development
Debugging
System design
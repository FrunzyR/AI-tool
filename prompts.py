def first_question_prompt(
    topic: str,
    interview_type: str,
    research_goal: str,
    interviewer_style: str
) -> str:
    return f"""
You are conducting a short qualitative interview.

Topic: {topic}
Interview type: {interview_type}
Research goal: {research_goal}
Interviewer style: {interviewer_style}

Start with one clear opening question.
The question should help understand the participant's perspective.

Return only the question.
"""


def probe_prompt(
    topic: str,
    research_goal: str,
    last_answer: str
) -> str:
    return f"""
Topic: {topic}
Research goal: {research_goal}

Participant's latest answer:
{last_answer}

Identify:
1. the most interesting point
2. one possible concern or uncertainty
3. one useful follow-up direction

Keep the answer short.
"""


def follow_up_question_prompt(
    topic: str,
    interview_type: str,
    research_goal: str,
    interviewer_style: str,
    transcript: str,
    probe_notes: str
) -> str:
    return f"""
You are conducting a short qualitative interview.

Topic: {topic}
Interview type: {interview_type}
Research goal: {research_goal}
Interviewer style: {interviewer_style}

Transcript so far:
{transcript}

Interview notes:
{probe_notes}

Ask one adaptive follow-up question.
Focus on the most relevant or unclear idea from the previous answer.
Do not repeat earlier questions.

Return only the question.
"""


def summary_prompt(
    topic: str,
    research_goal: str,
    transcript: str,
    probe_notes: str
) -> str:
    return f"""
Analyze the following qualitative interview.

Topic: {topic}
Research goal: {research_goal}

Transcript:
{transcript}

Interviewer notes:
{probe_notes}

Create a final interview report with these sections:

1. Executive Summary
2. Emerging Themes
3. Participant Perspective
4. Evidence and Key Statements
5. Overall Sentiment
6. Interviewer Observations
7. Areas of Uncertainty
8. Interview Quality Assessment
9. Constructive Feedback
10. Suggested Follow-up Questions

Write from the perspective of an interviewer.
Keep the tone professional, objective, and clear.
"""
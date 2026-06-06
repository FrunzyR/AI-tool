from datetime import datetime
from analysis import basic_analysis
from llm_client import ask_model
from prompts import (
    first_question_prompt,
    follow_up_question_prompt,
    probe_prompt,
    summary_prompt
)
from storage import save_interview


MIN_QUESTIONS = 3
MAX_QUESTIONS = 5
DEFAULT_QUESTIONS = 3


TOPICS = {
    "1": "AI in the workplace",
    "2": "Remote work",
    "3": "Productivity tools",
    "4": "Social media and mental health",
    "5": "Future of education",
    "6": "Scientific research",
    "7": "Startup ideas",
    "8": "Custom topic"
}


INTERVIEW_TYPES = {
    "1": "Research interview",
    "2": "Product feedback interview",
    "3": "Job interview",
    "4": "Startup validation interview",
    "5": "Personal reflection interview"
}


RESEARCH_GOALS = {
    "1": "Understand opinions and attitudes",
    "2": "Explore personal experiences",
    "3": "Identify concerns and risks",
    "4": "Discover needs and expectations",
    "5": "Understand motivations and decision factors"
}


INTERVIEWER_STYLES = {
    "1": "Researcher: calm, structured, and analytical",
    "2": "Journalist: curious, direct, and focused on overlooked details",
    "3": "Product manager: practical, focused on needs and pain points",
    "4": "HR interviewer: focused on examples, behavior, and reasoning",
    "5": "Mentor: supportive, reflective, and encouraging"
}


def choose_option(title: str, options: dict) -> str:
    print(f"\n{title}")

    for key, value in options.items():
        print(f"{key}. {value}")
    choice = input("Option: ").strip()

    return options.get(choice, list(options.values())[0])


def choose_topic() -> str:
    topic = choose_option("Choose a topic", TOPICS)

    if topic == "Custom topic":
        custom_topic = input("Enter topic: ").strip()
        if custom_topic:
            return custom_topic
        return "AI in the workplace"

    return topic


def choose_question_count() -> int:
    user_input = input("\nNumber of questions (3-5): ").strip()

    try:
        value = int(user_input)
    except ValueError:
        return DEFAULT_QUESTIONS

    return max(MIN_QUESTIONS, min(MAX_QUESTIONS, value))


def build_transcript(responses: list[dict]) -> str:
    transcript_lines = []

    for index, response in enumerate(responses, start=1):
        transcript_lines.append(
            f"Question {index}: {response['question']}"
        )
        transcript_lines.append(
            f"Answer {index}: {response['answer']}"
        )
        transcript_lines.append("")

    return "\n".join(transcript_lines)


def build_probe_notes(probes: list[dict]) -> str:
    note_lines = []

    for index, probe in enumerate(probes, start=1):
        note_lines.append(f"After answer {index}:")
        note_lines.append(probe["notes"])
        note_lines.append("")

    return "\n".join(note_lines)


def generate_question(
    question_number: int,
    topic: str,
    interview_type: str,
    research_goal: str,
    interviewer_style: str,
    responses: list[dict],
    probes: list[dict]
) -> str:
    if question_number == 1:
        prompt = first_question_prompt(
            topic,
            interview_type,
            research_goal,
            interviewer_style
        )
    else:
        transcript = build_transcript(responses)
        probe_notes = build_probe_notes(probes)

        prompt = follow_up_question_prompt(
            topic,
            interview_type,
            research_goal,
            interviewer_style,
            transcript,
            probe_notes
        )

    return ask_model(prompt)


def create_probe(
    topic: str,
    research_goal: str,
    answer: str
) -> str:
    # Extract useful notes for the next question
    prompt = probe_prompt(
        topic,
        research_goal,
        answer
    )

    return ask_model(prompt)


def print_setup(
    topic: str,
    interview_type: str,
    research_goal: str,
    interviewer_style: str,
    question_count: int
) -> None:
    print("\nInterview setup")
    print(f"Topic: {topic}")
    print(f"Type: {interview_type}")
    print(f"Goal: {research_goal}")
    print(f"Style: {interviewer_style}")
    print(f"Questions: {question_count}")


def print_basic_analysis(analysis: dict) -> None:
    stats = analysis["statistics"]
    sentiment = analysis["sentiment"]

    print("\nInterview statistics")
    print(f"Total words: {stats['word_count']}")
    print(f"Average answer length: {stats['average_answer_length']}")
    print(f"Longest answer: {stats['longest_answer_words']} words")
    print(f"Shortest answer: {stats['shortest_answer_words']} words")
    print(f"Response depth: {analysis['response_depth']}")

    print("\nBasic sentiment")
    print(f"Label: {sentiment['label']}")
    print(f"Score: {sentiment['score']}")
    print(f"Positive words: {sentiment['positive_words']}")
    print(f"Negative words: {sentiment['negative_words']}")


def run_interview() -> None:
    print("AI Interview Tool")

    topic = choose_topic()

    interview_type = choose_option(
        "Choose interview type",
        INTERVIEW_TYPES
    )

    research_goal = choose_option(
        "Choose interview goal",
        RESEARCH_GOALS
    )

    interviewer_style = choose_option(
        "Choose interviewer style",
        INTERVIEWER_STYLES
    )

    question_count = choose_question_count()

    print_setup(
        topic,
        interview_type,
        research_goal,
        interviewer_style,
        question_count
    )

    input("\nPress Enter to start the interview.")

    responses = []
    probes = []

    # Interview loop

    for question_number in range(1, question_count + 1):
        question = generate_question(
            question_number,
            topic,
            interview_type,
            research_goal,
            interviewer_style,
            responses,
            probes
        )

        print(f"\nInterviewer: {question}")
        answer = input("Your answer: ").strip()

        responses.append({
            "question": question,
            "answer": answer
        })

        probe_notes = create_probe(
            topic,
            research_goal,
            answer
        )

        probes.append({
            "answer_number": question_number,
            "notes": probe_notes
        })

    # Final report

    transcript = build_transcript(responses)
    probe_notes = build_probe_notes(probes)

    print("\nGenerating final report...")

    summary = ask_model(
        summary_prompt(
            topic,
            research_goal,
            transcript,
            probe_notes
        )
    )

    analysis = basic_analysis(responses)

    interview_data = {
        "topic": topic,
        "interview_type": interview_type,
        "research_goal": research_goal,
        "interviewer_style": interviewer_style,
        "question_count": question_count,
        "created_at": datetime.now().isoformat(),
        "responses": responses,
        "adaptive_probe_notes": probes,
        "summary": summary,
        "analysis": analysis
    }

    saved_file = save_interview(interview_data)

    print("\nFinal report")
    print(summary)

    print_basic_analysis(analysis)

    print(f"\nSaved file: {saved_file}")
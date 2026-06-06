POSITIVE_WORDS = {
    "good", "great", "helpful", "useful", "efficient",
    "productive", "easy", "better", "positive", "support",
    "improve", "save", "trust", "clear"
}

NEGATIVE_WORDS = {
    "bad", "hard", "difficult", "risk", "problem",
    "negative", "worried", "stress", "mistake", "fear",
    "concern", "replace", "confusing", "unclear"
}


def clean_words(text: str) -> list[str]:
    for char in ".,!?;:()[]{}\"'":
        text = text.replace(char, "")

    return text.lower().split()


def analyze_sentiment(text: str) -> dict:
    words = clean_words(text)

    positive_count = sum(1 for word in words if word in POSITIVE_WORDS)
    negative_count = sum(1 for word in words if word in NEGATIVE_WORDS)

    score = positive_count - negative_count

    if score > 1:
        label = "Positive"
    elif score < -1:
        label = "Negative"
    else:
        label = "Neutral or mixed"

    return {
        "label": label,
        "score": score,
        "positive_words": positive_count,
        "negative_words": negative_count
    }


def calculate_interview_stats(responses: list[dict]) -> dict:
    answer_lengths = [
        len(response["answer"].split())
        for response in responses
    ]

    if not answer_lengths:
        return {
            "word_count": 0,
            "average_answer_length": 0,
            "longest_answer_words": 0,
            "shortest_answer_words": 0
        }

    return {
        "word_count": sum(answer_lengths),
        "average_answer_length": round(
            sum(answer_lengths) / len(answer_lengths),
            2
        ),
        "longest_answer_words": max(answer_lengths),
        "shortest_answer_words": min(answer_lengths)
    }


def estimate_response_depth(average_answer_length: float) -> str:
    if average_answer_length >= 60:
        return "High"
    if average_answer_length >= 25:
        return "Medium"

    return "Low"


def basic_analysis(responses: list[dict]) -> dict:
    full_text = " ".join(
        response["answer"]
        for response in responses
    )

    stats = calculate_interview_stats(responses)

    return {
        "number_of_answers": len(responses),
        "statistics": stats,
        "sentiment": analyze_sentiment(full_text),
        "response_depth": estimate_response_depth(
            stats["average_answer_length"]
        )
    }
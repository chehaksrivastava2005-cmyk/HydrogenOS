from agents.research_agent import research_answer
import re

def summarize_research(query):

    result = research_answer(query)

    text = result["excerpt"]

    sentences = re.split(
        r'(?<=[.!?])\s+',
        text
    )

    useful = []

    keywords = [
        "result",
        "results",
        "showed",
        "demonstrate",
        "improve",
        "efficiency",
        "hydrogen",
        "KOH",
        "NaOH",
        "temperature",
        "pressure",
        "catalyst"
    ]

    for s in sentences:

        if any(
            k.lower() in s.lower()
            for k in keywords
        ):
            useful.append(s)

    summary = " ".join(
        useful[:5]
    )

    return {

        "question": query,

        "paper": result["paper"],

        "summary": summary

    }


if __name__ == "__main__":

    q = input("Question: ")

    r = summarize_research(q)

    print()

    print("="*80)

    print("QUESTION")
    print(r["question"])

    print()

    print("SOURCE PAPER")
    print(r["paper"])

    print()

    print("RESEARCH SUMMARY")
    print(r["summary"])

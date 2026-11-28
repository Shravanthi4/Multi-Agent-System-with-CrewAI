from crew import run_crew


if __name__ == "__main__":
    try:
        topic = input("Enter market research topic: ").strip()
    except EOFError:
        topic = ""
    if not topic:
        topic = "Analyse the electric vehicle market in India"
    report = run_crew(topic)
    print(report)

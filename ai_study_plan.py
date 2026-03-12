def generate_study_plan(history):

    weak_topics = {}

    for item in history:

        topic = item["topic"]

        if topic not in weak_topics:
            weak_topics[topic] = {"correct": 0, "total": 0}

        weak_topics[topic]["total"] += 1

        if item["correct"]:
            weak_topics[topic]["correct"] += 1

    plan = []

    for topic, stats in weak_topics.items():

        accuracy = stats["correct"] / stats["total"]

        if accuracy < 0.5:
            plan.append(f"Revise basics of {topic}")
        elif accuracy < 0.8:
            plan.append(f"Practice more problems on {topic}")
        else:
            plan.append(f"You are strong in {topic}, keep practicing")

    return plan
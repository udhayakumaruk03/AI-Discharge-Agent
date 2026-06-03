def validate_summary(summary):

    results = []

    if "Diagnosis" in summary:
        results.append("Diagnosis section present")

    else:
        results.append("Diagnosis section missing")

    if "Follow-up" in summary:
        results.append("Follow-up present")

    else:
        results.append("Follow-up missing")

    with open("traces/validation_log.txt", "a") as f:

        for result in results:

            f.write(result + "\n")

    return results
def detect_conflicts(summary):

    conflicts = []

    if "Penicillin" in summary and "Penicillin Allergy" in summary:

        conflicts.append(
            "Penicillin prescribed despite allergy"
        )

    if len(conflicts) == 0:

        conflicts.append("No conflicts detected")

    with open("traces/conflict_log.txt", "a") as f:

        for conflict in conflicts:

            f.write(conflict + "\n")

    return conflicts
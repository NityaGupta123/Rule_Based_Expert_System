def forward_chaining(facts, rules):

    inferred = set(facts)

    reasoning_steps = []

    changed = True

    while changed:

        changed = False

        for rule in rules:

            conditions = rule["if"]
            conclusion = rule["then"]

            if all(cond in inferred for cond in conditions):

                if conclusion not in inferred:

                    inferred.add(conclusion)

                    reasoning_steps.append(
                        f"{conditions} -> {conclusion}"
                    )

                    changed = True

    return inferred, reasoning_steps
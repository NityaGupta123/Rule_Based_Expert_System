from rules import rules
from inference import forward_chaining


def main():

    print("\nRule-Based Expert System")

    symptoms = input(
        "\nEnter symptoms separated by commas:\n"
    )

    facts = [
        x.strip().lower()
        for x in symptoms.split(",")
    ]

    conclusions, steps = forward_chaining(
        facts,
        rules
    )

    print("\nInference Results\n")

    for item in conclusions:
        print("-", item)

    print("\nReasoning Path\n")

    for step in steps:
        print(step)


if __name__ == "__main__":
    main()
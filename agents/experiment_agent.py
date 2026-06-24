def recommend_next_experiment(
    tested_currents
):

    tested_currents = sorted(
        tested_currents
    )

    largest_gap = 0

    recommendation = None

    for i in range(
        len(tested_currents)-1
    ):

        left = tested_currents[i]

        right = tested_currents[i+1]

        gap = right - left

        if gap > largest_gap:

            largest_gap = gap

            recommendation = (
                left + right
            ) / 2

    return recommendation


if __name__ == "__main__":

    tested = [
        0.8,
        1.5,
        2.2,
        4.2
    ]

    next_exp = (
        recommend_next_experiment(
            tested
        )
    )

    print()

    print(
        f"Recommended Current: "
        f"{next_exp:.2f} A"
    )

    print()

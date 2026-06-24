from agents.digital_twin_agent import (
    analyze_system
)

from agents.knowledge_agent import (
    explain
)

from agents.experiment_agent import (
    recommend_next_experiment
)

def planner():

    system = (
        analyze_system()
    )

    explanation = (
        explain()
    )

    recommendation = (
        recommend_next_experiment(
            [0.8,1.5,2.2,4.2]
        )
    )

    print()

    print('='*50)
    print('HYDROGEN OS')
    print('='*50)

    print()

    print(
        'Hydrogen Rate:',
        round(
            system['hydrogen'],
            2
        )
    )

    print(
        'Health:',
        round(
            system['health'],
            2
        )
    )

    print(
        'Power:',
        round(
            system['power'],
            2
        )
    )

    print()

    print(
        'Knowledge:',
        explanation
    )

    print()

    print(
        'Next Experiment:',
        round(
            recommendation,
            2
        ),
        'A'
    )

if __name__ == '__main__':

    planner()

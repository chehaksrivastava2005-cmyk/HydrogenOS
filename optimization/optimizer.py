import optuna

from optimization.objective import (
    objective_score
)

def objective(
    trial
):

    current = trial.suggest_float(
        'current',
        0.8,
        4.2
    )

    score = objective_score(
        current
    )

    return score

study = optuna.create_study(
    direction='maximize'
)

study.optimize(
    objective,
    n_trials=100
)

print()

print('='*50)

print('BEST OPERATING POINT')

print('='*50)

print()

print(
    f'Current: '
    f'{study.best_params["current"]:.4f} A'
)

print(
    f'Score: '
    f'{study.best_value:.4f}'
)

print()

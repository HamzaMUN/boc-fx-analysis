import extreme_clustering
import extremes_histogram
import g4_trajectories
import log_returns
import rolling_volatility
import sensitivity_heatmap
import trend_regression
import value_at_risk


STEPS = [
    ("G4 trajectories", g4_trajectories.main),
    ("Log returns", log_returns.main),
    ("Rolling volatility", rolling_volatility.main),
    ("Value at risk", value_at_risk.main),
    ("Extremes histogram", extremes_histogram.main),
    ("Sensitivity heatmap", sensitivity_heatmap.main),
    ("Extreme clustering", extreme_clustering.main),
    ("Trend regression", trend_regression.main),
]


def main():
    """Run each figure builder with progress."""
    for i, (name, fn) in enumerate(STEPS, 1):
        print(f"[{i}/{len(STEPS)}] {name}...")
        fn()
    print("All figures built in figures/.")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Generate data-driven GitHub portfolio breakdown chart across 31 public repositories."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "docs" / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)


def main() -> None:
    plt.rcParams["font.family"] = "DejaVu Sans"

    domains = [
        "Aerospace & MIL-STD-1553",
        "Robotics, SLAM & UR10",
        "Turkish NLP & LLMs",
        "Computer Vision",
        "ML & Deep Learning",
        "DevOps & Security Audit",
    ]
    # Exact counts across the 31 public project repositories on github.com/tastangh
    # Aerospace/1553 (8): satforecast, R_ECI_TO_LLA_CONVERTER, BasicCannonSimWithCICD,
    #   aim-bus-analyzer, aim-sample, aim-cpp-template, tcp-1553-bus-analyzer, MIL-STD-1553-Bus-Analyzer
    # Robotics/ROS/UR10 (7): particle-filter-localization, ros-multi-turtlebot-frontier-exploration,
    #   ros-global-local-planners, maze_mapper_robot, maze_solver_robot,
    #   ur10-linear-end-effector-motion, ur10-forward-kinematics-evaluation
    # Turkish NLP & LLM (5): TurkishNewsAnalysisWithML, TurkishReviewsAnalysisWithML,
    #   TRNewsAndReviewsClassifyWithLLM, Headline-Summary-Predict, instruction-finetuning-turkish-gpt2
    # Computer Vision (4): human-firearm-pair-detection-, tennis-cv-tracker,
    #   robot-motion-detection, hazmat-barrel-detection
    # ML & DL (4): InterviewResultClassifier, dnn-architecture-simulator,
    #   GestureSenseClassifier, MakeMoons_NN_SVM_Classification
    # DevOps & Security (3): Selenium-firefox, kubernetes-sample, WPA2-Hunter
    counts = [8, 7, 5, 4, 4, 3]
    colors = ["#1f77b4", "#2ca02c", "#ff7f0e", "#9467bd", "#17becf", "#d62728"]

    langs = ["Python\n(OOP + pytest)", "C / C++17\n(Make / CMake)", "Docker / K8s\n/ Bash"]
    lang_counts = [16, 12, 3]
    lang_colors = ["#3572A5", "#F34B7D", "#384D54"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.5), dpi=160, gridspec_kw={"width_ratios": [1.5, 1.0]})

    y = np.arange(len(domains))
    bars = ax1.barh(y, counts, color=colors, height=0.6)
    for b, c in zip(bars, counts):
        ax1.text(c + 0.18, b.get_y() + b.get_height() / 2.0, f"{c} repos", va="center", fontsize=9)
    ax1.set_yticks(y)
    ax1.set_yticklabels(domains)
    ax1.invert_yaxis()
    ax1.set_xlabel("Public Project Repositories")
    ax1.set_title("Public Engineering Portfolio by Domain (31 Projects)")
    ax1.set_xlim(0, max(counts) + 2.0)
    ax1.grid(axis="x", linestyle="--", alpha=0.45)

    bars2 = ax2.bar(langs, lang_counts, color=lang_colors, width=0.52)
    for b, c in zip(bars2, lang_counts):
        ax2.text(b.get_x() + b.get_width() / 2.0, c + 0.35, f"{c}", ha="center", va="bottom", fontsize=9.5)
    ax2.set_ylabel("Repositories")
    ax2.set_title("Primary Implementation Stack")
    ax2.set_ylim(0, max(lang_counts) + 3.5)
    ax2.grid(axis="y", linestyle="--", alpha=0.45)

    fig.tight_layout()
    fig.savefig(ASSETS / "portfolio-overview.png", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()

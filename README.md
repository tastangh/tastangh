# Mehmet Tastan (`tastangh`)

[![C++17](https://img.shields.io/badge/Systems-C%20%2F%20C%2B%2B17-00599C.svg)](#aerospace-avionics--simulation)
[![Python](https://img.shields.io/badge/ML%20%26%20CV-Python%203.12-3776AB.svg)](#turkish-nlp-llms--machine-learning)
[![Robotics](https://img.shields.io/badge/Robotics-ROS%20%2F%20Kinematics-22314E.svg)](#robotics-slam--manipulator-kinematics)
[![CI](https://img.shields.io/badge/Profile%20CI-GitHub%20Actions-2088FF.svg)](.github/workflows/ci.yml)

Space Simulation & Integration Software Engineer (MSc in Computer Engineering) focused on real-time satellite avionics (MIL-STD-1553B), astrodynamics, autonomous robotics (ROS, SLAM, UR10 kinematics), computer vision, and Turkish NLP/ML systems.

## Portfolio Overview

![Portfolio Overview](docs/assets/portfolio-overview.png)

*Distribution of 31 public project repositories across six engineering domains and primary implementation stacks, each backed by automated CI (`pytest`, `make test`, or `ctest`) and reproducible visuals.*

## Aerospace, Avionics & Simulation

| Repository | Scope | Core Stack |
| :--- | :--- | :--- |
| [`aim-bus-analyzer`](https://github.com/tastangh/aim-bus-analyzer) | MIL-STD-1553B BC/BM/RT suite & standalone 1 Mbps protocol analyzer | `C++17`, `CMake`, `wxWidgets` |
| [`tcp-1553-bus-analyzer`](https://github.com/tastangh/tcp-1553-bus-analyzer) | 70-byte TCP-1553 SIL stream decoder with POSIX loopback tests | `C++17`, `POSIX Sockets` |
| [`MIL-STD-1553-Bus-Analyzer`](https://github.com/tastangh/MIL-STD-1553-Bus-Analyzer) | DDC MIL-STD-1553 analyzer & standalone odd-parity `FrameCodec` | `C++17`, `MIT` (fork) |
| [`aim-sample`](https://github.com/tastangh/aim-sample) | Hardware-independent MIL-STD-1553B BC/RT/BM loopback HAL | `C++17`, `Make` |
| [`aim-cpp-template`](https://github.com/tastangh/aim-cpp-template) | CMake + CTest C++17 template with zero-allocation `RingBuffer` | `C++17`, `CMake`, `CTest` |
| [`satforecast`](https://github.com/tastangh/satforecast) | Orbital state forecasting with RK4 J2 ephemeris benchmark | `Python`, `NumPy` |
| [`R_ECI_TO_LLA_CONVERTER`](https://github.com/tastangh/R_ECI_TO_LLA_CONVERTER) | WGS-84 ECI-to-ECEF-to-LLA geodetic converter (`< 1e-5 m` roundtrip) | `Python`, `NumPy` |
| [`BasicCannonSimWithCICD`](https://github.com/tastangh/BasicCannonSimWithCICD) | Modular C11 2D ballistic simulator with unit tests & CI | `C11`, `Make` |

## Robotics, SLAM & Manipulator Kinematics

| Repository | Scope | Core Stack |
| :--- | :--- | :--- |
| [`particle-filter-localization`](https://github.com/tastangh/particle-filter-localization) | 2D Monte Carlo Localization (systematic resampling, `4.7 cm` RMSE) | `C++17`, `ROS` |
| [`ros-multi-turtlebot-frontier-exploration`](https://github.com/tastangh/ros-multi-turtlebot-frontier-exploration) | Multi-robot BFS frontier exploration (`2.97x` 4-robot speedup) | `Python`, `ROS` |
| [`ros-global-local-planners`](https://github.com/tastangh/ros-global-local-planners) | Boustrophedon coverage + Pure Pursuit tracker (`7.3 cm` CTE) | `C++17`, `ROS` |
| [`maze_mapper_robot`](https://github.com/tastangh/maze_mapper_robot) | Log-odds raycasting `OccupancyGridMapper` + ROS node | `C++17`, `ROS` |
| [`maze_solver_robot`](https://github.com/tastangh/maze_solver_robot) | Wall-follower, BFS, and A* grid pathfinding comparison | `C++17`, `ROS` |
| [`ur10-linear-end-effector-motion`](https://github.com/tastangh/ur10-linear-end-effector-motion) | UR10 DH forward kinematics & Damped Least Squares IK (`0.001 mm` err) | `C++17`, `ROS` |
| [`ur10-forward-kinematics-evaluation`](https://github.com/tastangh/ur10-forward-kinematics-evaluation) | 9-transform UR10 FK solver validated vs. Gazebo (`0.556 mm` residual) | `C++17`, `ROS` |

## Computer Vision

| Repository | Scope | Core Stack |
| :--- | :--- | :--- |
| [`human-firearm-pair-detection-`](https://github.com/tastangh/human-firearm-pair-detection-) | RGB vs. YCbCr YOLOv8 human-firearm pair detection benchmark | `Python`, `YOLOv8` |
| [`tennis-cv-tracker`](https://github.com/tastangh/tennis-cv-tracker) | Real-time HSV + Kalman tennis ball & court telemetry tracker | `Python`, `OpenCV` |
| [`robot-motion-detection`](https://github.com/tastangh/robot-motion-detection) | Rectified grid Harris corner robot motion classifier (4-video eval) | `Python`, `OpenCV` |
| [`hazmat-barrel-detection`](https://github.com/tastangh/hazmat-barrel-detection) | DOT placard SIFT keypoint matching + NMS barrel detector | `Python`, `OpenCV` |

## Turkish NLP, LLMs & Machine Learning

| Repository | Scope | Core Stack |
| :--- | :--- | :--- |
| [`TurkishNewsAnalysisWithML`](https://github.com/tastangh/TurkishNewsAnalysisWithML) | TTC-4900 Turkish news embedding & classifier benchmark | `Python`, `MIT` |
| [`TurkishReviewsAnalysisWithML`](https://github.com/tastangh/TurkishReviewsAnalysisWithML) | TRSAv1 Turkish sentiment embedding benchmark | `Python` |
| [`TRNewsAndReviewsClassifyWithLLM`](https://github.com/tastangh/TRNewsAndReviewsClassifyWithLLM) | Zero-shot LLM label compliance & distribution audit | `Python` |
| [`Headline-Summary-Predict`](https://github.com/tastangh/Headline-Summary-Predict) | Turkish headline/summary ROUGE & BERTScore evaluation | `Python` (fork) |
| [`instruction-finetuning-turkish-gpt2`](https://github.com/tastangh/instruction-finetuning-turkish-gpt2) | Turkish GPT-2 LoRA instruction fine-tuning & parameter budget | `Python`, `LoRA` |
| [`dnn-architecture-simulator`](https://github.com/tastangh/dnn-architecture-simulator) | Pure-NumPy neural network engine + PyQt5 visual builder | `Python`, `PyQt5` |
| [`GestureSenseClassifier`](https://github.com/tastangh/GestureSenseClassifier) | 11-model EMG hand-gesture classification benchmark | `Python`, `NumPy` |
| [`InterviewResultClassifier`](https://github.com/tastangh/InterviewResultClassifier) | Pure-NumPy neural classifier & 55-run hyperparameter sweep | `Python`, `NumPy` |
| [`MakeMoons_NN_SVM_Classification`](https://github.com/tastangh/MakeMoons_NN_SVM_Classification) | Pure-NumPy MLP vs. RBF-SVM decision boundary study (`100%` test acc) | `Python`, `NumPy` |

## DevOps, Containers & Authorized Security Auditing

| Repository | Scope | Core Stack |
| :--- | :--- | :--- |
| [`kubernetes-sample`](https://github.com/tastangh/kubernetes-sample) | Hardened 2-tier Flask/Nginx Kustomize stack with YAML validation | `Kubernetes`, `Docker` |
| [`Selenium-firefox`](https://github.com/tastangh/Selenium-firefox) | Multi-stage headless Firefox + Robot Framework test container | `Docker`, `Robot Framework` |
| [`WPA2-Hunter`](https://github.com/tastangh/WPA2-Hunter) | Authorized wireless audit scripts + IEEE 802.11i PBKDF2 analyzer | `Bash`, `Python` |

## Engineering Stack

- **Systems & Avionics:** C11, C++17, CMake, Make, MIL-STD-1553B (AIM / DDC / TCP-SIL), POSIX Sockets, Linux
- **Robotics & Simulation:** ROS (Noetic), Gazebo, Particle Filters, Occupancy Grid Mapping, DH Kinematics & IK
- **ML, NLP & Vision:** Python 3.12, NumPy, SciPy, OpenCV, PyTorch, LoRA/PEFT, Robot Framework
- **Infrastructure & CI:** Docker (multi-stage), Kubernetes / Kustomize, GitHub Actions, GitLab CI

# Robot Control and CI/CD

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)
![Git](https://img.shields.io/badge/Git-Version_Control-F05032?style=flat-square&logo=git&logoColor=white)
![Ubuntu](https://img.shields.io/badge/Ubuntu-24.04-E95420?style=flat-square&logo=ubuntu&logoColor=white)
![Robot CI](https://github.com/shyfa1/robot-shyfa/actions/workflows/ci.yml/badge.svg)
![Release](https://img.shields.io/badge/Release-v0.1.0-blue?style=flat-square)

## About the Project

A robotics software development project focused on PID control,
version control, collaborative development, and continuous
integration using GitHub Actions.

## Core Features

- Python-based PID controller.
- Anti-windup protection using integral clamping.
- Configurable integral limits.
- Automated unit testing.
- Feature branch development and peer review.
- Version management and release documentation.

## Unit Testing

Run the PID controller unit tests:

```bash
cd ros2_ws/src/robot_control
python3 -m unittest -v test_pid
```

| Test Case | Status |
| :--- | :---: |
| Proportional | Passed |
| Integral | Passed |
| Derivative | Passed |
| Controller Reset | Passed |
| Invalid Time Step | Passed |
| Positive Integral Limit | Passed |
| Negative Integral Limit | Passed |
| Integral Recovery | Passed |

**Test Result: 8/8 Passed**

## Continuous Integration

GitHub Actions automatically runs unit tests on push
and pull request events to verify code functionality.

## Release

[v0.1.0 - Initial PID Controller Release](https://github.com/shyfa1/robot-shyfa/releases/tag/v0.1.0)

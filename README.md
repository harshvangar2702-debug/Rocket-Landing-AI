<div align="center">

# 🚀 Rocket Landing AI

**Learning to land, one episode at a time.**

A reinforcement learning experiment with PPO and Gymnasium's LunarLander.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Algorithm](https://img.shields.io/badge/Algorithm-PPO-8B5CF6)
![Environment](https://img.shields.io/badge/Environment-LunarLander--v3-22C55E)
![Framework](https://img.shields.io/badge/Framework-Stable--Baselines3-F59E0B)

[Demo](#demo) · [Quick start](#quick-start) · [Training](#training) · [Checkpoints](#checkpoints)

![Animated LunarLander gameplay showing the agent approaching the landing pad](assets/landing-demo.gif)

</div>

## The project

An agent learns to control a simulated lander using **Proximal Policy Optimization (PPO)**. It observes the lander's state, chooses a discrete thruster action, and learns from rewards collected during interaction with the environment.

This repository includes a random-action reference, a trained-agent demonstration, a script for continuing training, and two saved checkpoints. It is a simulation experiment, not software for controlling a physical rocket or drone.

## Demo

The animation above is a 12-second excerpt of the supplied gameplay recording. A longer, 20-second clip is available below. Both show only the simulation window; desktop content, audio, and source metadata have been removed.

**[▶ Watch or download the gameplay video](assets/landing-demo.mp4)**

The recording is illustrative. It is not a controlled benchmark or proof that the additionally trained checkpoint outperforms the baseline.

## Quick start

Use **Python 3.12** and run commands from the repository root. A graphical desktop is required for the demonstration scripts.

```bash
git clone https://github.com/harshvangar2702-debug/Rocket-Landing-AI.git
cd Rocket-Landing-AI
python -m venv .venv
```

Activate the environment:

| Platform | Command |
| --- | --- |
| Windows PowerShell | `.\.venv\Scripts\Activate.ps1` |
| macOS / Linux | `source .venv/bin/activate` |

Install dependencies, then watch the baseline agent:

```bash
python -m pip install --upgrade pip
python -m pip install swig
python -m pip install -r requirements.txt
python test.py
```

`test.py` runs five episodes with deterministic action selection and prints each episode's reward. Environment resets are not explicitly seeded, so results can vary between runs.

> Dependency pins reflect the original environment and saved-model metadata. A fresh installation has not yet been verified. If Box2D needs compilation, a working C++ build toolchain may also be required. The original virtual environment is intentionally excluded; create your own.

### Try random actions

```bash
python random_agent.py
```

This runs 3,000 random actions and resets the environment whenever an episode ends. It provides a visual reference for behavior without a trained policy.

## Training

```bash
python train.py
```

The script loads `rocket_baseline.zip` on CPU, continues learning for a requested 500,000 additional steps, and saves `rocket_improved_training.zip`. Existing timestep accounting is retained with `reset_num_timesteps=False`.

**Each invocation starts from the baseline and overwrites the additionally trained checkpoint when it finishes.** Back up that file if you want to keep it. Saving happens at the end; interrupted training is not checkpointed automatically.

The saved configuration writes TensorBoard logs to `logs/`:

```bash
tensorboard --logdir logs
```

## Checkpoints

| Checkpoint | Recorded training steps | Purpose |
| --- | ---: | --- |
| `rocket_baseline.zip` | 1,001,472 | Loaded by the demonstration and continuation scripts |
| `rocket_improved_training.zip` | 1,503,232 | Saved result of additional training |

Step counts are read from the included checkpoint metadata. PPO collects batches of experience, so the actual step count can exceed the requested budget.

Both checkpoints record seed `42`, learning rate `0.0003`, rollout length `2,048`, batch size `64`, ten optimization epochs, and discount factor `0.99`.

To watch the additionally trained agent, change the load line in `test.py` to:

```python
model = PPO.load("rocket_improved_training")
```

The filename “improved” describes the intended training outcome. No matched-seed evaluation is included, so a performance improvement has not been established.

## Repository map

```text
Rocket-Landing-AI/
├── assets/
│   ├── landing-demo.gif          # Inline gameplay preview
│   └── landing-demo.mp4          # Cropped, silent gameplay clip
├── random_agent.py               # Random-action demonstration
├── test.py                       # Five-episode baseline demonstration
├── train.py                      # Continue training from the baseline
├── rocket_baseline.zip           # Baseline PPO checkpoint
├── rocket_improved_training.zip  # Additionally trained PPO checkpoint
├── requirements.txt
└── README.md
```

## Current limits

- `test.py` is a visual demonstration, not an automated test suite.
- There is no fixed-seed comparison, aggregate evaluation report, or measured success rate.
- The original script that trained the baseline from scratch is not included.
- Execution and dependency installation were not revalidated during repository preparation because the local Python installation was unavailable.
- Saved models contain serialized Python objects. Load checkpoints only from sources you trust.

## Built with

[Gymnasium](https://github.com/Farama-Foundation/Gymnasium) · [Stable-Baselines3](https://github.com/DLR-RM/stable-baselines3) · [PyTorch](https://github.com/pytorch/pytorch) · [TensorBoard](https://github.com/tensorflow/tensorboard)

Created by [Harsh Vangar](https://github.com/harshvangar2702-debug).

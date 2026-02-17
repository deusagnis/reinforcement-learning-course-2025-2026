# Reinforcement Learning Course (2025-2026)

The repository contains homework assignments for the Reinforcement Learning course. 
Various reinforcement learning algorithms (Expected Sarsa, DQN, A2C, DDPG, Dyna-Q) have been implemented, and the results of their training in Gymnasium environments are provided.

## Installation of Dependencies

The project uses **Poetry** for dependency management:

```bash
poetry install
```

## Homework Assignments

### 1. Taxi-v3 (Expected Sarsa)
**Date:** 2025-11-12  
**Task:** Agent for an environment with a finite set of states and actions.  
**Notebook:** [`2025-11-12-homework.ipynb`](playground/notebooks/2025-11-12-homework.ipynb)

**Results:**
![Training Curve](playground/notebooks/demo/2025-11-12_homework_taxi-v3_expected_sarsa_tc.png)
![Gameplay](playground/notebooks/demo/2025-11-12_homework_taxi-v3_expected_sarsa_play.gif)

---

### 2. LunarLander-v3 (DQN)
**Date:** 2025-11-19  
**Task:** DQN with replay buffer and soft target network updates.  
**Notebook:** [`2025-11-19_homework.ipynb`](playground/notebooks/2025-11-19_homework.ipynb)

**Results:**
![Training Curve](playground/notebooks/demo/2025-11-19_homework_LunarLander-v3_dqn_tc.png)
![Gameplay](playground/notebooks/demo/2025-11-19_homework_LunarLander-v3_dqn_play.gif)

---

### 3. ContinuousCarRacing-v3 (A2C & DDPG)
**Date:** 2025-11-26  
**Task:** Policy-based algorithms for continuous action space.  
**Notebook:** [`2025-11-26_homework.ipynb`](playground/notebooks/2025-11-26_homework.ipynb)

**A2C Results:**
![Training Curve Entropy](playground/notebooks/demo/2025-11-26_homework_ContinuousCarRacing-v3_a2c_tc-e.png)
![Training Curve Steps](playground/notebooks/demo/2025-11-26_homework_ContinuousCarRacing-v3_a2c_tc-s.png)
![Gameplay](playground/notebooks/demo/2025-12-10_homework_ContinuousCarRacing-v3_a2c_play.gif)

**DDPG Results:**
![Training Curve Entropy](playground/notebooks/demo/2025-11-26_homework_ContinuousCarRacing-v3_ddpg_tc-e.png)
![Training Curve Steps](playground/notebooks/demo/2025-11-26_homework_ContinuousCarRacing-v3_ddpg_tc-s.png)
![Gameplay](playground/notebooks/demo/2025-11-26_homework_ContinuousCarRacing-v3_ddpg_play.gif)

---

### 4. SlipperyFrozenLake-v1 (Dyna-Q vs Q-Learning)
**Date:** 2025-12-10  
**Task:** Training a Dyna-Q agent in a stochastic environment and comparing it with standard Q-learning.  
**Notebook:** [`2025-12-10_homework.ipynb`](playground/notebooks/2025-12-10_homework.ipynb)

**Q-Learning Results:**
![Training Curve](playground/notebooks/demo/2025-12-10_homework_SlipperyFrozenLake-v1_q-learning_tc.png)
![Gameplay](playground/notebooks/demo/2025-12-10_homework_SlipperyFrozenLake-v1_q-learning_play.gif)

**Dyna-Q Results:**
![Training Curve](playground/notebooks/demo/2025-12-10_homework_SlipperyFrozenLake-v1_dyna-q_tc.png)
![Gameplay](playground/notebooks/demo/2025-12-10_homework_SlipperyFrozenLake-v1_dyna-q_play.gif)
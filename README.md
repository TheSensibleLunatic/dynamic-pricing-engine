# AI-Powered Dynamic Pricing Engine

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white" alt="TensorFlow"/>
  <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" alt="scikit-learn"/>
  <img src="https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask"/>
</p>

<p align="center">
  A system that uses real-time market data and machine learning to suggest optimal pricing for e-commerce products, maximizing revenue.
</p>

---

## 💡 The Problem Statement

Most online stores use simple, static pricing. They might run a "20% off" sale, but they're leaving money on the table by not reacting to real-time market changes. For example, what if a major competitor just ran out of stock of a popular item? That's a perfect opportunity to slightly increase the price. What if it's 2 AM and sales are slow? Maybe a small, temporary discount could attract late-night shoppers. This lack of adaptability represents a significant loss in potential revenue.

## 🚀 The Solution: A Technical Deep-Dive

This project implements a **Dynamic Pricing Engine** to address this challenge. The system constantly monitors real-time data feeds and uses a machine learning model to recommend the optimal price for each product at any given moment.

The core of the system is a **Reinforcement Learning (RL) agent**, specifically a Deep Q-Network (DQN), built using TensorFlow. The RL approach is ideal here because it allows the agent to learn a pricing *policy* by exploring the consequences of its actions in a simulated environment.

1.  **Environment Simulation:** I built a simulated e-commerce environment based on historical sales data. This environment models customer demand elasticity, competitor pricing effects, and inventory levels.
2.  **State Representation:** The "state" for the RL agent includes features like the current time of day, inventory level for the product, competitor prices, and recent sales velocity.
3.  **Action Space:** The agent's "actions" are to either increase the price by a small percentage, decrease it, or keep it the same.
4.  **Reward Function:** The agent is "rewarded" based on the total revenue generated in the next time step. This incentivizes it to learn actions that lead to long-term revenue maximization, not just short-term sales.
5.  **API Deployment:** The trained RL agent is served via a **Flask API**. The API can be queried with the current state of a product, and it returns the recommended pricing action.

This engine allows an e-commerce platform to move from static, guess-based pricing to an intelligent, automated strategy that adapts to the market in real-time.

## 🛠️ Tech Stack

- **Language:** Python
- **Machine Learning:** TensorFlow (for Deep Q-Network), Scikit-learn, Pandas
- **API Framework:** Flask
- **Core Concepts:** Reinforcement Learning, Dynamic Pricing, Time-Series Analysis, Revenue Optimization

## ⚙️ Getting Started

### Prerequisites

Ensure you have Python 3.8+ and pip installed.

```bash
pip install -r requirements.txt
```

### Installation & Setup

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/[YourUsername]/dynamic-pricing-engine.git
    ```
2.  **Navigate to the project directory and install dependencies.**
3.  **Train the RL agent:**
    ```bash
    python src/train_rl_agent.py
    ```
4.  **Run the pricing API:**
    ```bash
    python src/app.py
    ```

## 📜 License

This project is licensed under the MIT License - see the `LICENSE` file for details.

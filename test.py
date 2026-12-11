
import gymnasium as gym
from stable_baselines3 import PPO

env = gym.make("LunarLander-v3", render_mode="human")

model = PPO.load("rocket_baseline")

for episode in range(5):

    obs, info = env.reset()
    done = False
    score = 0

    while not done:

        action, _ = model.predict(obs, deterministic=True)

        obs, reward, terminated, truncated, info = env.step(action)

        score += reward
        done = terminated or truncated

    print("Episode:", episode + 1)
    print("Score:", score)

env.close()

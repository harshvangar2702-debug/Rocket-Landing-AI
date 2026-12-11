
import gymnasium as gym
from stable_baselines3 import PPO

# Create environment
env = gym.make("LunarLander-v3")

# Load your previously trained AI
model = PPO.load("rocket_baseline", env=env, device="cpu")

print("Previous model loaded successfully!")

# Continue training for 500,000 additional steps
model.learn(
    total_timesteps=500000,
    reset_num_timesteps=False
)

# Save improved model separately
model.save("rocket_improved_training")

print("Additional training completed!")

env.close()

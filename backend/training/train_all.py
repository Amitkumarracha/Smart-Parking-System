import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
from environment.parking_env import CollegeParkingEnv
from agents.q_learning_agent import QLearningAgent
from agents.sarsa_agent import SARSAAgent
from agents.dqn_agent import DQNAgent
import json
from tqdm import tqdm

def train_q_learning(env, episodes=5000, save_path='models/q_learning_agent.pkl'):
    """Train Q-Learning Agent"""
    print("\n" + "="*60)
    print("Training Q-Learning Agent")
    print("="*60)
    
    agent = QLearningAgent()
    rewards_history = []
    
    for episode in tqdm(range(episodes), desc="Q-Learning"):
        state, _ = env.reset()
        total_reward = 0
        done = False
        
        while not done:
            action = agent.get_action(state, training=True)
            next_state, reward, done, truncated, info = env.step(action)
            agent.update(state, action, reward, next_state, done)
            
            state = next_state
            total_reward += reward
        
        agent.decay_epsilon()
        rewards_history.append(total_reward)
        
        # Track training history
        if episode % 100 == 0:
            avg_reward = np.mean(rewards_history[-100:])
            agent.training_history['episodes'].append(episode)
            agent.training_history['rewards'].append(total_reward)
            agent.training_history['epsilons'].append(agent.epsilon)
            agent.training_history['avg_rewards'].append(avg_reward)
    
    # Save agent
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    agent.save(save_path)
    
    print(f"\nFinal Average Reward (last 100 episodes): {np.mean(rewards_history[-100:]):.2f}")
    return agent, rewards_history

def train_sarsa(env, episodes=5000, save_path='models/sarsa_agent.pkl'):
    """Train SARSA Agent"""
    print("\n" + "="*60)
    print("Training SARSA Agent")
    print("="*60)
    
    agent = SARSAAgent()
    rewards_history = []
    
    for episode in tqdm(range(episodes), desc="SARSA"):
        state, _ = env.reset()
        action = agent.get_action(state, training=True)
        total_reward = 0
        done = False
        
        while not done:
            next_state, reward, done, truncated, info = env.step(action)
            next_action = agent.get_action(next_state, training=True)
            
            # SARSA update uses next_action (on-policy)
            agent.update(state, action, reward, next_state, next_action, done)
            
            state = next_state
            action = next_action
            total_reward += reward
        
        agent.decay_epsilon()
        rewards_history.append(total_reward)
        
        # Track training history
        if episode % 100 == 0:
            avg_reward = np.mean(rewards_history[-100:])
            agent.training_history['episodes'].append(episode)
            agent.training_history['rewards'].append(total_reward)
            agent.training_history['epsilons'].append(agent.epsilon)
            agent.training_history['avg_rewards'].append(avg_reward)
    
    # Save agent
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    agent.save(save_path)
    
    print(f"\nFinal Average Reward (last 100 episodes): {np.mean(rewards_history[-100:]):.2f}")
    return agent, rewards_history

def train_dqn(env, episodes=5000, save_path='models/dqn_agent.pth'):
    """Train DQN Agent"""
    print("\n" + "="*60)
    print("Training DQN Agent")
    print("="*60)
    
    agent = DQNAgent()
    rewards_history = []
    losses = []
    
    for episode in tqdm(range(episodes), desc="DQN"):
        state, _ = env.reset()
        total_reward = 0
        done = False
        episode_losses = []
        
        while not done:
            action = agent.get_action(state, training=True)
            next_state, reward, done, truncated, info = env.step(action)
            
            agent.remember(state, action, reward, next_state, done)
            loss = agent.replay()
            
            if loss is not None:
                episode_losses.append(loss)
            
            state = next_state
            total_reward += reward
        
        agent.decay_epsilon()
        rewards_history.append(total_reward)
        
        # Track training history
        if episode % 100 == 0:
            avg_reward = np.mean(rewards_history[-100:])
            avg_loss = np.mean(episode_losses) if episode_losses else 0
            agent.training_history['episodes'].append(episode)
            agent.training_history['rewards'].append(total_reward)
            agent.training_history['losses'].append(avg_loss)
            agent.training_history['epsilons'].append(agent.epsilon)
            agent.training_history['avg_rewards'].append(avg_reward)
            losses.append(avg_loss)
    
    # Save agent
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    agent.save(save_path)
    
    print(f"\nFinal Average Reward (last 100 episodes): {np.mean(rewards_history[-100:]):.2f}")
    return agent, rewards_history

def main():
    """Train all three algorithms"""
    env = CollegeParkingEnv()
    
    # Train Q-Learning
    q_agent, q_rewards = train_q_learning(env, episodes=5000)
    
    # Train SARSA
    sarsa_agent, sarsa_rewards = train_sarsa(env, episodes=5000)
    
    # Train DQN
    dqn_agent, dqn_rewards = train_dqn(env, episodes=5000)
    
    # Save comparison results
    results = {
        'q_learning': {
            'final_avg_reward': float(np.mean(q_rewards[-100:])),
            'max_reward': float(np.max(q_rewards)),
            'min_reward': float(np.min(q_rewards))
        },
        'sarsa': {
            'final_avg_reward': float(np.mean(sarsa_rewards[-100:])),
            'max_reward': float(np.max(sarsa_rewards)),
            'min_reward': float(np.min(sarsa_rewards))
        },
        'dqn': {
            'final_avg_reward': float(np.mean(dqn_rewards[-100:])),
            'max_reward': float(np.max(dqn_rewards)),
            'min_reward': float(np.min(dqn_rewards))
        }
    }
    
    with open('models/training_results.json', 'w') as f:
        json.dump(results, f, indent=2)
    
    print("\n" + "="*60)
    print("Training Complete!")
    print("="*60)
    print("\nFinal Results:")
    for algo, metrics in results.items():
        print(f"\n{algo.upper()}:")
        print(f"  Average Reward: {metrics['final_avg_reward']:.2f}")
        print(f"  Max Reward: {metrics['max_reward']:.2f}")

if __name__ == "__main__":
    main()

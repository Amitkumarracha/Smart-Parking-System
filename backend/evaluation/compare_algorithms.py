import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from environment.parking_env import CollegeParkingEnv
from agents.q_learning_agent import QLearningAgent
from agents.sarsa_agent import SARSAAgent
from agents.dqn_agent import DQNAgent
import json

sns.set_style("whitegrid")

def evaluate_agent(agent, env, episodes=100):
    """Evaluate trained agent"""
    total_rewards = []
    successful_parkings = []
    wrong_assignments = []
    overflow_counts = []
    
    for _ in range(episodes):
        state, _ = env.reset()
        done = False
        episode_reward = 0
        
        while not done:
            action = agent.get_action(state, training=False)
            next_state, reward, done, truncated, info = env.step(action)
            episode_reward += reward
            state = next_state
        
        total_rewards.append(episode_reward)
        successful_parkings.append(info['successful_parkings'])
        wrong_assignments.append(info['wrong_assignments'])
        overflow_counts.append(info['overflow_count'])
    
    return {
        'avg_reward': np.mean(total_rewards),
        'std_reward': np.std(total_rewards),
        'avg_successful': np.mean(successful_parkings),
        'avg_wrong': np.mean(wrong_assignments),
        'avg_overflow': np.mean(overflow_counts),
        'success_rate': np.mean(successful_parkings) / (np.mean(successful_parkings) + np.mean(wrong_assignments)) * 100
    }

def plot_training_curves(agents_data, save_path='evaluation/training_comparison.png'):
    """Plot training curves for all algorithms"""
    plt.figure(figsize=(15, 5))
    
    # Plot 1: Rewards over episodes
    plt.subplot(1, 3, 1)
    for name, agent in agents_data.items():
        history = agent.training_history
        plt.plot(history['episodes'], history['avg_rewards'], label=name, linewidth=2)
    plt.xlabel('Episode', fontsize=12)
    plt.ylabel('Average Reward (last 100 eps)', fontsize=12)
    plt.title('Learning Curves Comparison', fontsize=14, fontweight='bold')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # Plot 2: Epsilon decay
    plt.subplot(1, 3, 2)
    for name, agent in agents_data.items():
        history = agent.training_history
        plt.plot(history['episodes'], history['epsilons'], label=name, linewidth=2)
    plt.xlabel('Episode', fontsize=12)
    plt.ylabel('Epsilon (Exploration Rate)', fontsize=12)
    plt.title('Exploration Decay', fontsize=14, fontweight='bold')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # Plot 3: Final performance comparison
    plt.subplot(1, 3, 3)
    names = list(agents_data.keys())
    final_rewards = [agent.training_history['avg_rewards'][-1] for agent in agents_data.values()]
    colors = ['#3498db', '#e74c3c', '#2ecc71']
    bars = plt.bar(names, final_rewards, color=colors, alpha=0.7, edgecolor='black')
    plt.ylabel('Final Average Reward', fontsize=12)
    plt.title('Final Performance', fontsize=14, fontweight='bold')
    plt.xticks(rotation=15)
    
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}', ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    plt.tight_layout()
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"Training curves saved to {save_path}")
    plt.close()

def plot_evaluation_metrics(eval_results, save_path='evaluation/evaluation_metrics.png'):
    """Plot evaluation metrics comparison"""
    plt.figure(figsize=(15, 10))
    
    algorithms = list(eval_results.keys())
    
    # Plot 1: Average Reward
    plt.subplot(2, 3, 1)
    rewards = [eval_results[algo]['avg_reward'] for algo in algorithms]
    stds = [eval_results[algo]['std_reward'] for algo in algorithms]
    bars = plt.bar(algorithms, rewards, yerr=stds, capsize=5, color=['#3498db', '#e74c3c', '#2ecc71'], alpha=0.7)
    plt.ylabel('Average Reward', fontsize=11)
    plt.title('Average Reward per Episode', fontsize=12, fontweight='bold')
    plt.xticks(rotation=15)
    
    # Plot 2: Success Rate
    plt.subplot(2, 3, 2)
    success_rates = [eval_results[algo]['success_rate'] for algo in algorithms]
    bars = plt.bar(algorithms, success_rates, color=['#3498db', '#e74c3c', '#2ecc71'], alpha=0.7)
    plt.ylabel('Success Rate (%)', fontsize=11)
    plt.title('Parking Success Rate', fontsize=12, fontweight='bold')
    plt.ylim([0, 100])
    plt.xticks(rotation=15)
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}%', ha='center', va='bottom', fontsize=9)
    
    # Plot 3: Wrong Assignments
    plt.subplot(2, 3, 3)
    wrong = [eval_results[algo]['avg_wrong'] for algo in algorithms]
    bars = plt.bar(algorithms, wrong, color=['#e74c3c', '#e74c3c', '#e74c3c'], alpha=0.7)
    plt.ylabel('Wrong Assignments', fontsize=11)
    plt.title('Average Wrong Zone Assignments', fontsize=12, fontweight='bold')
    plt.xticks(rotation=15)
    
    # Plot 4: Successful Parkings
    plt.subplot(2, 3, 4)
    successful = [eval_results[algo]['avg_successful'] for algo in algorithms]
    bars = plt.bar(algorithms, successful, color=['#2ecc71', '#2ecc71', '#2ecc71'], alpha=0.7)
    plt.ylabel('Successful Parkings', fontsize=11)
    plt.title('Average Successful Parkings', fontsize=12, fontweight='bold')
    plt.xticks(rotation=15)
    
    # Plot 5: Overflow Usage
    plt.subplot(2, 3, 5)
    overflow = [eval_results[algo]['avg_overflow'] for algo in algorithms]
    bars = plt.bar(algorithms, overflow, color=['#f39c12', '#f39c12', '#f39c12'], alpha=0.7)
    plt.ylabel('Overflow Redirects', fontsize=11)
    plt.title('Average Overflow Redirects', fontsize=12, fontweight='bold')
    plt.xticks(rotation=15)
    
    # Plot 6: Comparison Radar Chart
    plt.subplot(2, 3, 6, projection='polar')
    categories = ['Reward', 'Success Rate', 'Low Wrong\nAssignments']
    N = len(categories)
    angles = [n / float(N) * 2 * np.pi for n in range(N)]
    angles += angles[:1]
    
    ax = plt.gca()
    for algo in algorithms:
        values = [
            eval_results[algo]['avg_reward'] / 1000,  # Normalize
            eval_results[algo]['success_rate'] / 100,
            1 - (eval_results[algo]['avg_wrong'] / 50)  # Invert and normalize
        ]
        values += values[:1]
        ax.plot(angles, values, 'o-', linewidth=2, label=algo)
        ax.fill(angles, values, alpha=0.15)
    
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(categories, size=9)
    ax.set_ylim(0, 1)
    plt.title('Overall Performance', fontsize=12, fontweight='bold', pad=20)
    plt.legend(loc='upper right', bbox_to_anchor=(1.3, 1.0))
    
    plt.tight_layout()
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"Evaluation metrics saved to {save_path}")
    plt.close()

def main():
    """Compare all trained algorithms"""
    print("\n" + "="*60)
    print("Algorithm Comparison & Evaluation")
    print("="*60)
    
    env = CollegeParkingEnv()
    
    # Load trained agents
    print("\nLoading trained agents...")
    q_agent = QLearningAgent()
    q_agent.load('models/q_learning_agent.pkl')
    
    sarsa_agent = SARSAAgent()
    sarsa_agent.load('models/sarsa_agent.pkl')
    
    dqn_agent = DQNAgent()
    dqn_agent.load('models/dqn_agent.pth')
    
    agents_data = {
        'Q-Learning': q_agent,
        'SARSA': sarsa_agent,
        'DQN': dqn_agent
    }
    
    # Plot training curves
    print("\nGenerating training comparison plots...")
    plot_training_curves(agents_data)
    
    # Evaluate agents
    print("\nEvaluating agents...")
    eval_results = {}
    for name, agent in agents_data.items():
        print(f"  Evaluating {name}...")
        eval_results[name] = evaluate_agent(agent, env, episodes=100)
    
    # Plot evaluation metrics
    print("\nGenerating evaluation plots...")
    plot_evaluation_metrics(eval_results)
    
    # Save results
    results_json = {algo: {k: float(v) for k, v in metrics.items()} 
                    for algo, metrics in eval_results.items()}
    
    with open('evaluation/evaluation_results.json', 'w') as f:
        json.dump(results_json, f, indent=2)
    
    # Print summary
    print("\n" + "="*60)
    print("Evaluation Results Summary")
    print("="*60)
    for algo, metrics in eval_results.items():
        print(f"\n{algo}:")
        print(f"  Average Reward: {metrics['avg_reward']:.2f} ± {metrics['std_reward']:.2f}")
        print(f"  Success Rate: {metrics['success_rate']:.2f}%")
        print(f"  Avg Successful Parkings: {metrics['avg_successful']:.2f}")
        print(f"  Avg Wrong Assignments: {metrics['avg_wrong']:.2f}")
        print(f"  Avg Overflow Redirects: {metrics['avg_overflow']:.2f}")
    
    print("\n" + "="*60)

if __name__ == "__main__":
    main()

import numpy as np
import pickle
from collections import defaultdict

class QLearningAgent:
    """Q-Learning Agent for Parking System"""
    
    def __init__(self, state_shape=(11, 11, 4, 3, 3, 3), n_actions=5, 
                 learning_rate=0.1, gamma=0.95, epsilon=1.0, 
                 epsilon_min=0.01, epsilon_decay=0.995):
        
        self.state_shape = state_shape
        self.n_actions = n_actions
        self.alpha = learning_rate
        self.gamma = gamma
        self.epsilon = epsilon
        self.epsilon_min = epsilon_min
        self.epsilon_decay = epsilon_decay
        
        # Initialize Q-table using defaultdict for memory efficiency
        self.q_table = defaultdict(lambda: np.zeros(n_actions))
        
        self.training_history = {
            'episodes': [],
            'rewards': [],
            'epsilons': [],
            'avg_rewards': []
        }
    
    def get_action(self, state, training=True):
        """Epsilon-greedy action selection"""
        state_key = tuple(state)
        
        if training and np.random.random() < self.epsilon:
            return np.random.randint(self.n_actions)
        else:
            return np.argmax(self.q_table[state_key])
    
    def update(self, state, action, reward, next_state, done):
        """Q-Learning update rule (off-policy)"""
        state_key = tuple(state)
        next_state_key = tuple(next_state)
        
        # Q-Learning: Q(s,a) = Q(s,a) + α[r + γ max Q(s',a') - Q(s,a)]
        current_q = self.q_table[state_key][action]
        max_next_q = np.max(self.q_table[next_state_key]) if not done else 0
        
        new_q = current_q + self.alpha * (reward + self.gamma * max_next_q - current_q)
        self.q_table[state_key][action] = new_q
    
    def decay_epsilon(self):
        """Decay exploration rate"""
        self.epsilon = max(self.epsilon_min, self.epsilon * self.epsilon_decay)
    
    def save(self, filepath):
        """Save Q-table and training history"""
        data = {
            'q_table': dict(self.q_table),
            'training_history': self.training_history,
            'epsilon': self.epsilon
        }
        with open(filepath, 'wb') as f:
            pickle.dump(data, f)
        print(f"Q-Learning agent saved to {filepath}")
    
    def load(self, filepath):
        """Load Q-table and training history"""
        with open(filepath, 'rb') as f:
            data = pickle.load(f)
        self.q_table = defaultdict(lambda: np.zeros(self.n_actions), data['q_table'])
        self.training_history = data['training_history']
        self.epsilon = data['epsilon']
        print(f"Q-Learning agent loaded from {filepath}")

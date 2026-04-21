from flask import Flask, jsonify, request
from flask_cors import CORS
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from environment.parking_env import CollegeParkingEnv
from agents.q_learning_agent import QLearningAgent
from agents.sarsa_agent import SARSAAgent
from agents.dqn_agent import DQNAgent
import numpy as np
import json

app = Flask(__name__)
CORS(app)

# Global variables
env = None
agents = {}
current_agent = None
current_state = None
episode_history = []

def initialize_environment():
    """Initialize the parking environment"""
    global env, current_state
    env = CollegeParkingEnv()
    current_state, _ = env.reset()
    return env

def load_agents():
    """Load all trained agents"""
    global agents
    
    try:
        q_agent = QLearningAgent()
        q_agent.load('models/q_learning_agent.pkl')
        agents['q_learning'] = q_agent
    except:
        print("Q-Learning agent not found")
    
    try:
        sarsa_agent = SARSAAgent()
        sarsa_agent.load('models/sarsa_agent.pkl')
        agents['sarsa'] = sarsa_agent
    except:
        print("SARSA agent not found")
    
    try:
        dqn_agent = DQNAgent()
        dqn_agent.load('models/dqn_agent.pth')
        agents['dqn'] = dqn_agent
    except:
        print("DQN agent not found")
    
    return agents

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'message': 'Smart Parking API is running'})

@app.route('/api/initialize', methods=['POST'])
def initialize():
    """Initialize environment and load agents"""
    global current_agent
    
    initialize_environment()
    load_agents()
    
    data = request.json
    agent_type = data.get('agent', 'dqn')
    current_agent = agents.get(agent_type)
    
    return jsonify({
        'status': 'initialized',
        'available_agents': list(agents.keys()),
        'current_agent': agent_type,
        'state': current_state.tolist()
    })

@app.route('/api/reset', methods=['POST'])
def reset_environment():
    """Reset the environment"""
    global current_state, episode_history
    
    if env is None:
        initialize_environment()
    
    current_state, _ = env.reset()
    episode_history = []
    
    return jsonify({
        'status': 'reset',
        'state': current_state.tolist(),
        'zone_a': int(env.zone_a),
        'zone_b': int(env.zone_b),
        'zone_c': int(env.zone_c),
        'vehicle_type': int(env.vehicle),
        'time_step': int(env.time_step)
    })

@app.route('/api/step', methods=['POST'])
def take_step():
    """Take a step in the environment"""
    global current_state, episode_history
    
    if env is None or current_agent is None:
        return jsonify({'error': 'Environment not initialized'}), 400
    
    # Get action from agent
    action = current_agent.get_action(current_state, training=False)
    
    # Take step
    next_state, reward, done, truncated, info = env.step(action)
    
    # Store history
    step_data = {
        'state': current_state.tolist(),
        'action': int(action),
        'reward': float(reward),
        'next_state': next_state.tolist(),
        'zone_a': int(info['zone_a']),
        'zone_b': int(info['zone_b']),
        'zone_c': int(info['zone_c']),
        'vehicle_type': int(info['vehicle_type']),
        'action_taken': int(info['action_taken']),
        'time_step': int(env.time_step)
    }
    episode_history.append(step_data)
    
    current_state = next_state
    
    action_names = ['Zone A', 'Zone B', 'Zone C', 'Overflow', 'Display FULL']
    vehicle_names = ['Bike', 'Car', 'Bus']
    
    return jsonify({
        'action': int(action),
        'action_name': action_names[action],
        'reward': float(reward),
        'done': bool(done),
        'state': next_state.tolist(),
        'zone_a': int(info['zone_a']),
        'zone_a_capacity': env.ZONE_A_CAP,
        'zone_b': int(info['zone_b']),
        'zone_b_capacity': env.ZONE_B_CAP,
        'zone_c': int(info['zone_c']),
        'zone_c_capacity': env.ZONE_C_CAP,
        'vehicle_type': int(info['vehicle_type']),
        'vehicle_name': vehicle_names[info['vehicle_type']],
        'successful_parkings': int(info['successful_parkings']),
        'wrong_assignments': int(info['wrong_assignments']),
        'overflow_count': int(info['overflow_count']),
        'total_vehicles': int(info['total_vehicles']),
        'time_step': int(env.time_step)
    })

@app.route('/api/agent', methods=['POST'])
def switch_agent():
    """Switch to a different agent"""
    global current_agent
    
    data = request.json
    agent_type = data.get('agent')
    
    if agent_type not in agents:
        return jsonify({'error': f'Agent {agent_type} not available'}), 400
    
    current_agent = agents[agent_type]
    
    return jsonify({
        'status': 'switched',
        'current_agent': agent_type
    })

@app.route('/api/history', methods=['GET'])
def get_history():
    """Get episode history"""
    return jsonify({
        'history': episode_history,
        'length': len(episode_history)
    })

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get current statistics"""
    if env is None:
        return jsonify({'error': 'Environment not initialized'}), 400
    
    return jsonify({
        'zone_a': int(env.zone_a),
        'zone_a_capacity': env.ZONE_A_CAP,
        'zone_a_percentage': float(env.zone_a / env.ZONE_A_CAP * 100),
        'zone_b': int(env.zone_b),
        'zone_b_capacity': env.ZONE_B_CAP,
        'zone_b_percentage': float(env.zone_b / env.ZONE_B_CAP * 100),
        'zone_c': int(env.zone_c),
        'zone_c_capacity': env.ZONE_C_CAP,
        'zone_c_percentage': float(env.zone_c / env.ZONE_C_CAP * 100),
        'time_step': int(env.time_step),
        'successful_parkings': int(env.successful_parkings),
        'wrong_assignments': int(env.wrong_assignments),
        'overflow_count': int(env.overflow_count),
        'total_vehicles': int(env.total_vehicles)
    })

@app.route('/api/training-results', methods=['GET'])
def get_training_results():
    """Get training results"""
    try:
        with open('models/training_results.json', 'r') as f:
            results = json.load(f)
        return jsonify(results)
    except:
        return jsonify({'error': 'Training results not found'}), 404

@app.route('/api/evaluation-results', methods=['GET'])
def get_evaluation_results():
    """Get evaluation results"""
    try:
        with open('evaluation/evaluation_results.json', 'r') as f:
            results = json.load(f)
        return jsonify(results)
    except:
        return jsonify({'error': 'Evaluation results not found'}), 404

if __name__ == '__main__':
    print("Starting Smart Parking API...")
    print("Initializing environment...")
    initialize_environment()
    print("Loading agents...")
    load_agents()
    print(f"Loaded agents: {list(agents.keys())}")
    print("\nAPI running on http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)

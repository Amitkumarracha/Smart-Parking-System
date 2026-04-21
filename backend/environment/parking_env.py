import gymnasium as gym
import numpy as np
from gymnasium import spaces

class CollegeParkingEnv(gym.Env):
    """Custom Environment for College Parking System using Reinforcement Learning"""
    
    metadata = {'render_modes': ['human']}
    
    def __init__(self):
        super(CollegeParkingEnv, self).__init__()
        
        # Zone capacities
        self.ZONE_A_CAP = 100  # Bikes
        self.ZONE_B_CAP = 50   # Cars
        self.ZONE_C_CAP = 3    # Buses
        
        # State space: [A_occupancy%, B_occupancy%, C_occupancy, vehicle_type, time_slot, queue_length]
        # A_occupancy: 0-10 (0%, 10%, ..., 100%)
        # B_occupancy: 0-10 (0%, 10%, ..., 100%)
        # C_occupancy: 0-3 (actual count)
        # vehicle_type: 0=bike, 1=car, 2=bus
        # time_slot: 0=morning(8-10), 1=afternoon(10-2), 2=evening(2-4)
        # queue_length: 0=empty, 1=moderate, 2=high
        self.observation_space = spaces.MultiDiscrete([11, 11, 4, 3, 3, 3])
        
        # Action space: 0=ZoneA, 1=ZoneB, 2=ZoneC, 3=Overflow, 4=Display FULL
        self.action_space = spaces.Discrete(5)
        
        self.reset()
    
    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        
        self.zone_a = 0
        self.zone_b = 0
        self.zone_c = 0
        self.time_step = 0
        self.queue = 0
        self.total_vehicles = 0
        self.successful_parkings = 0
        self.wrong_assignments = 0
        self.overflow_count = 0
        
        self.vehicle = self._spawn_vehicle()
        
        return self._get_state(), {}
    
    def _spawn_vehicle(self):
        """Spawn vehicle based on time-aware probabilities"""
        time_slot = self.time_step // 30
        
        if time_slot == 0:  # Morning (8-10 AM) - Bike rush
            prob = [0.70, 0.25, 0.05]
        elif time_slot == 1:  # Afternoon (10-2 PM) - Car heavy
            prob = [0.30, 0.60, 0.10]
        else:  # Evening (2-4 PM) - Bus rush
            prob = [0.20, 0.30, 0.50]
        
        return np.random.choice([0, 1, 2], p=prob)
    
    def _get_state(self):
        """Return current state as numpy array"""
        zone_a_pct = min(10, (self.zone_a * 10) // self.ZONE_A_CAP)
        zone_b_pct = min(10, (self.zone_b * 10) // self.ZONE_B_CAP)
        zone_c_count = self.zone_c
        time_slot = min(2, self.time_step // 30)
        
        return np.array([
            zone_a_pct,
            zone_b_pct,
            zone_c_count,
            self.vehicle,
            time_slot,
            self.queue
        ], dtype=np.int32)
    
    def step(self, action):
        """Execute action and return next state, reward, done, info"""
        reward = 0
        vehicle = self.vehicle
        self.total_vehicles += 1
        
        # Action 0: Assign to Zone A (Bikes)
        if action == 0:
            if vehicle == 0 and self.zone_a < self.ZONE_A_CAP:
                self.zone_a += 1
                reward = +20
                self.successful_parkings += 1
            elif self.zone_a >= self.ZONE_A_CAP:
                reward = -50  # Tried to assign to full zone
            else:
                reward = -15  # Wrong vehicle type
                self.wrong_assignments += 1
        
        # Action 1: Assign to Zone B (Cars)
        elif action == 1:
            if vehicle == 1 and self.zone_b < self.ZONE_B_CAP:
                self.zone_b += 1
                reward = +20
                self.successful_parkings += 1
            elif self.zone_b >= self.ZONE_B_CAP:
                reward = -50
            else:
                reward = -15
                self.wrong_assignments += 1
        
        # Action 2: Assign to Zone C (Buses)
        elif action == 2:
            if vehicle == 2 and self.zone_c < self.ZONE_C_CAP:
                self.zone_c += 1
                reward = +20
                self.successful_parkings += 1
                # Penalty if bus blocks gate (high queue)
                if self.queue == 2:
                    reward -= 30
            elif self.zone_c >= self.ZONE_C_CAP:
                reward = -50
            else:
                reward = -15
                self.wrong_assignments += 1
        
        # Action 3: Redirect to Overflow
        elif action == 3:
            reward = +10
            self.overflow_count += 1
        
        # Action 4: Display FULL sign
        elif action == 4:
            if self.zone_a >= self.ZONE_A_CAP and self.zone_b >= self.ZONE_B_CAP:
                reward = +5
            else:
                reward = -20  # Displayed FULL when space available
        
        # Simulate random departures (20% chance)
        if np.random.random() < 0.2:
            if self.zone_a > 0:
                self.zone_a -= 1
            if self.zone_b > 0 and np.random.random() < 0.15:
                self.zone_b -= 1
            if self.zone_c > 0 and np.random.random() < 0.1:
                self.zone_c -= 1
        
        # Update queue based on occupancy
        total_occupancy = (self.zone_a / self.ZONE_A_CAP + 
                          self.zone_b / self.ZONE_B_CAP) / 2
        if total_occupancy > 0.8:
            self.queue = 2
        elif total_occupancy > 0.5:
            self.queue = 1
        else:
            self.queue = 0
        
        # Move to next time step
        self.time_step += 1
        self.vehicle = self._spawn_vehicle()
        
        # Episode ends after 90 time steps (1 day simulation)
        done = self.time_step >= 90
        truncated = False
        
        info = {
            'zone_a': self.zone_a,
            'zone_b': self.zone_b,
            'zone_c': self.zone_c,
            'vehicle_type': vehicle,
            'action_taken': action,
            'successful_parkings': self.successful_parkings,
            'wrong_assignments': self.wrong_assignments,
            'overflow_count': self.overflow_count,
            'total_vehicles': self.total_vehicles
        }
        
        return self._get_state(), reward, done, truncated, info
    
    def render(self, mode='human'):
        """Render the environment state"""
        print(f"\n=== Time Step: {self.time_step} ===")
        print(f"Zone A (Bikes): {self.zone_a}/{self.ZONE_A_CAP}")
        print(f"Zone B (Cars): {self.zone_b}/{self.ZONE_B_CAP}")
        print(f"Zone C (Buses): {self.zone_c}/{self.ZONE_C_CAP}")
        print(f"Incoming Vehicle: {['Bike', 'Car', 'Bus'][self.vehicle]}")
        print(f"Queue Status: {['Low', 'Moderate', 'High'][self.queue]}")

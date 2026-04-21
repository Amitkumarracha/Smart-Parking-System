import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_parking_dataset(days=30, output_file='vehicle_arrivals.csv'):
    """
    Generate synthetic parking data mimicking real college traffic patterns
    
    Args:
        days: Number of days to simulate
        output_file: Output CSV filename
    """
    
    np.random.seed(42)
    rows = []
    
    start_date = datetime(2026, 3, 1, 8, 0)  # Start from March 1, 2026, 8 AM
    
    for day in range(days):
        current_date = start_date + timedelta(days=day)
        is_weekend = current_date.weekday() >= 5
        
        # Fewer vehicles on weekends
        arrival_probability = 0.15 if is_weekend else 0.30
        
        # Simulate 8 hours (8 AM to 4 PM) = 480 minutes
        for minute in range(480):
            hour = 8 + minute // 60
            minute_of_hour = minute % 60
            
            # Time-based vehicle type probabilities
            if 8 <= hour < 10:  # Morning rush - bikes dominate
                vtype_prob = [0.75, 0.20, 0.05]
            elif 10 <= hour < 14:  # Afternoon - cars increase
                vtype_prob = [0.40, 0.55, 0.05]
            else:  # Evening - bus rush
                vtype_prob = [0.20, 0.30, 0.50]
            
            # Decide if vehicle arrives this minute
            if np.random.random() < arrival_probability:
                vehicle_type = np.random.choice(['bike', 'car', 'bus'], p=vtype_prob)
                
                # Add some randomness to queue length
                if hour in [9, 13, 15]:  # Peak hours
                    queue_length = np.random.choice([1, 2, 3], p=[0.3, 0.5, 0.2])
                else:
                    queue_length = np.random.choice([0, 1, 2], p=[0.6, 0.3, 0.1])
                
                rows.append({
                    'date': current_date.strftime('%Y-%m-%d'),
                    'day_of_week': current_date.strftime('%A'),
                    'hour': hour,
                    'minute': minute_of_hour,
                    'vehicle_type': vehicle_type,
                    'queue_length': queue_length,
                    'is_weekend': is_weekend
                })
    
    # Create DataFrame
    df = pd.DataFrame(rows)
    
    # Add statistics
    print(f"\n{'='*60}")
    print(f"Dataset Generation Complete")
    print(f"{'='*60}")
    print(f"Total vehicles: {len(df)}")
    print(f"Days simulated: {days}")
    print(f"\nVehicle Distribution:")
    print(df['vehicle_type'].value_counts())
    print(f"\nHourly Distribution:")
    print(df['hour'].value_counts().sort_index())
    print(f"\nQueue Length Distribution:")
    print(df['queue_length'].value_counts().sort_index())
    
    # Save to CSV
    df.to_csv(output_file, index=False)
    print(f"\nDataset saved to: {output_file}")
    print(f"{'='*60}\n")
    
    return df

if __name__ == "__main__":
    generate_parking_dataset(days=30, output_file='vehicle_arrivals.csv')

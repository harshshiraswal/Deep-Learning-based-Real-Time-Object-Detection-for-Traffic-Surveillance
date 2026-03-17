# table_performance_metrics.py
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def create_detection_accuracy_table():
    """Generate Table 4.2: Detection Accuracy Analysis"""
    
    data = {
        'Vehicle Class': ['Cars', 'Motorcycles', 'Buses', 'Trucks', 'Overall'],
        'Precision': [0.89, 0.82, 0.94, 0.91, 0.89],
        'Recall': [0.85, 0.78, 0.91, 0.88, 0.85],
        'mAP@0.5': [0.87, 0.80, 0.92, 0.89, 0.87]
    }
    
    df = pd.DataFrame(data)
    
    # Create styled table
    fig, ax = plt.subplots(figsize=(10, 3))
    ax.axis('tight')
    ax.axis('off')
    
    table = ax.table(
        cellText=df.values,
        colLabels=df.columns,
        cellLoc='center',
        loc='center',
        colColours=['#e8f4f8', '#f0f8f0', '#fff8f0', '#f8f0f8']
    )
    
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1.2, 2)
    
    # Color code the values
    for i in range(1, len(df)+1):
        for j in range(1, len(df.columns)):
            cell = table[(i, j)]
            value = float(cell.get_text().get_text())
            if value >= 0.9:
                cell.set_facecolor('#d4edda')  # Green for high values
            elif value >= 0.8:
                cell.set_facecolor('#fff3cd')  # Yellow for medium values
            else:
                cell.set_facecolor('#f8d7da')  # Red for low values
    
    plt.title('Table 4.2: Detection Accuracy Analysis by Vehicle Class', 
              fontsize=12, fontweight='bold', pad=20)
    plt.tight_layout()
    plt.savefig('detection_accuracy_table.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return df

def create_vehicle_counting_table():
    """Generate Table 4.3: Vehicle Counting Accuracy"""
    
    data = {
        'Time Interval': ['08:00 - 08:15', '08:15 - 08:30', '08:30 - 08:45', '08:45 - 09:00', 'Overall'],
        'Actual Count': [42, 56, 63, 48, 209],
        'System Count': [39, 52, 59, 45, 195],
        'Accuracy (%)': [92.9, 92.9, 93.7, 93.8, 93.3]
    }
    
    df = pd.DataFrame(data)
    
    fig, ax = plt.subplots(figsize=(10, 3))
    ax.axis('tight')
    ax.axis('off')
    
    table = ax.table(
        cellText=df.values,
        colLabels=df.columns,
        cellLoc='center',
        loc='center',
        colColours=['#f0f0f0', '#e8f4f8', '#f0f8f0', '#fff0f0']
    )
    
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1.2, 2)
    
    plt.title('Table 4.3: Vehicle Counting Accuracy During Field Testing', 
              fontsize=12, fontweight='bold', pad=20)
    plt.tight_layout()
    plt.savefig('counting_accuracy_table.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return df

def create_performance_metrics_chart():
    """Generate performance metrics visualization"""
    
    classes = ['Cars', 'Motorcycles', 'Buses', 'Trucks']
    precision = [0.89, 0.82, 0.94, 0.91]
    recall = [0.85, 0.78, 0.91, 0.88]
    
    x = np.arange(len(classes))
    width = 0.35
    
    fig, ax = plt.subplots(figsize=(10, 6))
    bars1 = ax.bar(x - width/2, precision, width, label='Precision', color='#4CAF50')
    bars2 = ax.bar(x + width/2, recall, width, label='Recall', color='#2196F3')
    
    ax.set_xlabel('Vehicle Class')
    ax.set_ylabel('Score')
    ax.set_title('Detection Performance by Vehicle Class', fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(classes)
    ax.legend()
    ax.set_ylim(0, 1.0)
    
    # Add value labels on bars
    for bars in [bars1, bars2]:
        for bar in bars:
            height = bar.get_height()
            ax.annotate(f'{height:.2f}',
                       xy=(bar.get_x() + bar.get_width() / 2, height),
                       xytext=(0, 3),
                       textcoords="offset points",
                       ha='center', va='bottom', fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('performance_metrics_chart.png', dpi=300, bbox_inches='tight')
    plt.show()

if __name__ == "__main__":
    print("🔄 Generating Performance Metrics Tables and Charts...")
    
    df1 = create_detection_accuracy_table()
    print("\n📊 Detection Accuracy Table:")
    print(df1.to_string(index=False))
    
    df2 = create_vehicle_counting_table()
    print("\n📈 Vehicle Counting Accuracy Table:")
    print(df2.to_string(index=False))
    
    create_performance_metrics_chart()
    print("\n✅ All tables and charts saved as PNG files")
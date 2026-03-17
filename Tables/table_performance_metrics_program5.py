# table_performance_metrics.py
import pandas as pd
import matplotlib.pyplot as plt

def create_detection_accuracy_table():
    """Create detection accuracy table"""
    
    data = {
        'Vehicle Class': ['Cars', 'Motorcycles', 'Buses', 'Trucks', 'Overall'],
        'Precision': [0.89, 0.82, 0.94, 0.91, 0.89],
        'Recall': [0.85, 0.78, 0.91, 0.88, 0.85],
        'mAP@0.5': [0.87, 0.80, 0.92, 0.89, 0.87]
    }
    
    df = pd.DataFrame(data)
    
    fig, ax = plt.subplots(figsize=(10, 3))
    ax.axis('tight')
    ax.axis('off')
    
    table = ax.table(
        cellText=df.values,
        colLabels=df.columns,
        cellLoc='center',
        loc='center'
    )
    
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1.2, 2)
    
    # Color coding
    for i in range(1, len(df)+1):
        for j in range(1, len(df.columns)):
            cell = table[(i, j)]
            value = float(cell.get_text().get_text())
            if value >= 0.9:
                cell.set_facecolor('#c8e6c9')  # Green
            elif value >= 0.85:
                cell.set_facecolor('#fff9c4')  # Yellow
            else:
                cell.set_facecolor('#ffcdd2')  # Red
    
    # Header color
    for j in range(len(df.columns)):
        table[(0, j)].set_facecolor('#4CAF50')
        table[(0, j)].set_text_props(weight='bold', color='white')
    
    plt.title('Detection Accuracy Analysis by Vehicle Class', 
              fontsize=12, fontweight='bold', pad=20)
    plt.tight_layout()
    plt.savefig('detection_accuracy_table.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return df

def create_counting_accuracy_table():
    """Create vehicle counting accuracy table"""
    
    data = {
        'Time Interval': ['08:00 - 08:15', '08:15 - 08:30', '08:30 - 08:45', '08:45 - 09:00', 'Overall'],
        'Actual Count': [42, 56, 63, 48, 209],
        'System Count': [39, 52, 59, 45, 195],
        'Accuracy': ['92.9%', '92.9%', '93.7%', '93.8%', '93.3%']
    }
    
    df = pd.DataFrame(data)
    
    fig, ax = plt.subplots(figsize=(10, 3))
    ax.axis('tight')
    ax.axis('off')
    
    table = ax.table(
        cellText=df.values,
        colLabels=df.columns,
        cellLoc='center',
        loc='center'
    )
    
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1.2, 2)
    
    # Color coding for accuracy
    for i in range(1, len(df)+1):
        accuracy = float(table[(i, 3)].get_text().get_text().replace('%', ''))
        if accuracy >= 93.5:
            table[(i, 3)].set_facecolor('#c8e6c9')
        elif accuracy >= 93.0:
            table[(i, 3)].set_facecolor('#fff9c4')
        else:
            table[(i, 3)].set_facecolor('#ffcdd2')
    
    # Header color
    for j in range(len(df.columns)):
        table[(0, j)].set_facecolor('#2196F3')
        table[(0, j)].set_text_props(weight='bold', color='white')
    
    plt.title('Vehicle Counting Accuracy During Field Testing', 
              fontsize=12, fontweight='bold', pad=20)
    plt.tight_layout()
    plt.savefig('counting_accuracy_table.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return df

if __name__ == "__main__":
    print("🔄 Generating Performance Metrics Tables...")
    
    df1 = create_detection_accuracy_table()
    print("\n📊 Detection Accuracy Table:")
    print(df1.to_string(index=False))
    
    df2 = create_counting_accuracy_table()
    print("\n📈 Counting Accuracy Table:")
    print(df2.to_string(index=False))
    
    print("✅ Tables saved as PNG files")
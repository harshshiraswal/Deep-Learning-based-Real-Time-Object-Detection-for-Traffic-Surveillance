# table_yolo_comparison.py
import pandas as pd
import matplotlib.pyplot as plt

def create_yolo_comparison_table():
    """Generate Table 2.2: YOLO Version Comparison for Traffic Surveillance"""
    
    data = {
        'YOLO Version': ['YOLOv3', 'YOLOv4', 'YOLOv5', 'YOLOv8'],
        'mAP@0.5': [33.0, 43.5, 45.4, 53.9],
        'FPS': [20, 17, 28, 35],
        'Model Size (MB)': [235, 244, 27, 6.7],
        'FLOPS (Billion)': [8.5, 12.1, 10.6, 8.2],
        'Key Feature': [
            'Feature Pyramid Networks',
            'CSPDarknet53 + PANet',
            'Anchor-free Detection',
            'C2f Module + Task-Aligned Assigner'
        ]
    }
    
    df = pd.DataFrame(data)
    
    # Create styled table
    fig, ax = plt.subplots(figsize=(14, 4))
    ax.axis('tight')
    ax.axis('off')
    
    table = ax.table(
        cellText=df.values,
        colLabels=df.columns,
        cellLoc='center',
        loc='center',
        colColours=['#f2f2f2']*len(df.columns)
    )
    
    table.auto_set_font_size(False)
    table.set_fontsize(9)
    table.scale(1.2, 2)
    
    plt.title('Table 2.2: YOLO Version Comparison for Traffic Surveillance', 
              fontsize=14, fontweight='bold', pad=20)
    plt.tight_layout()
    plt.savefig('yolo_comparison_table.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return df

def create_computational_efficiency_chart():
    """Generate computational efficiency comparison chart"""
    
    versions = ['YOLOv3', 'YOLOv4', 'YOLOv5', 'YOLOv8']
    flops = [8.5, 12.1, 10.6, 8.2]
    model_sizes = [235, 244, 27, 6.7]
    fps = [20, 17, 28, 35]
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    
    # FLOPS comparison
    bars1 = ax1.bar(versions, flops, color=['#ff6b6b', '#4ecdc4', '#45b7d1', '#96ceb4'])
    ax1.set_title('Computational Requirements (FLOPS)', fontweight='bold')
    ax1.set_ylabel('Billion FLOPS')
    ax1.bar_label(bars1, padding=3)
    
    # Model size comparison
    bars2 = ax2.bar(versions, model_sizes, color=['#ff6b6b', '#4ecdc4', '#45b7d1', '#96ceb4'])
    ax2.set_title('Model Size Comparison', fontweight='bold')
    ax2.set_ylabel('Model Size (MB)')
    ax2.bar_label(bars2, padding=3)
    
    plt.tight_layout()
    plt.savefig('yolo_efficiency_chart.png', dpi=300, bbox_inches='tight')
    plt.show()

if __name__ == "__main__":
    print("🔄 Generating YOLO Comparison Tables and Charts...")
    
    df = create_yolo_comparison_table()
    print("\n📊 YOLO Version Comparison Table:")
    print(df.to_string(index=False))
    
    create_computational_efficiency_chart()
    print("\n✅ Tables and charts saved as 'yolo_comparison_table.png' and 'yolo_efficiency_chart.png'")
# table_comparative_analysis.py
import pandas as pd
import matplotlib.pyplot as plt

def create_comparative_analysis_table():
    """Create comparative analysis table"""
    
    data = {
        'Method': ['Faster R-CNN [6]', 'SSD MobileNet [7]', 'YOLOv5s [8]', 'YOLOv8n (Proposed)'],
        'mAP@0.5': [0.76, 0.74, 0.80, 0.87],
        'FPS': [8, 22, 25, 28],
        'Model Size (MB)': [525, 23, 27, 6.7],
        'Hardware Req.': ['High', 'Medium', 'Medium', 'Low']
    }
    
    df = pd.DataFrame(data)
    
    fig, ax = plt.subplots(figsize=(12, 3))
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
    
    # Color coding - highlight our method
    for i in range(1, len(df)+1):
        if i == 4:  # Our method row
            for j in range(len(df.columns)):
                table[(i, j)].set_facecolor('#e8f5e8')  # Light green
                table[(i, j)].set_text_props(weight='bold')
    
    # Color code hardware requirements
    hardware_colors = {'High': '#ffcdd2', 'Medium': '#fff9c4', 'Low': '#c8e6c9'}
    for i in range(1, len(df)+1):
        hw_req = table[(i, 4)].get_text().get_text()
        table[(i, 4)].set_facecolor(hardware_colors.get(hw_req, 'white'))
    
    # Header color
    for j in range(len(df.columns)):
        table[(0, j)].set_facecolor('#9C27B0')
        table[(0, j)].set_text_props(weight='bold', color='white')
    
    plt.title('Comparative Analysis of Deep Learning Methods for Traffic Surveillance', 
              fontsize=12, fontweight='bold', pad=20)
    plt.tight_layout()
    plt.savefig('comparative_analysis_table.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return df

if __name__ == "__main__":
    print("🔄 Generating Comparative Analysis Table...")
    df = create_comparative_analysis_table()
    print("\n📋 Comparative Analysis Table:")
    print(df.to_string(index=False))
    print("✅ Table saved as 'comparative_analysis_table.png'")
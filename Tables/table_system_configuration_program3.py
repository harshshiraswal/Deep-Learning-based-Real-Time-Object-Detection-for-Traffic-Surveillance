# table_system_configuration.py
import pandas as pd
import matplotlib.pyplot as plt

def create_system_configuration_table():
    """Create system configuration table for bench testing"""
    
    data = [
        ['Primary Processing Unit', 'Apple MacBook Air M3 (2024)', '[13]'],
        ['', '• Chip: Apple M3 (8-core CPU, 10-core GPU)', ''],
        ['', '• Memory: 16GB Unified RAM', ''],
        ['', '• Storage: 256GB SSD', ''],
        ['', '• Webcam: 1080p FaceTime HD Camera', ''],
        ['Camera Mount System', 'Amazon Basics 60-inch Tripod', '[14]'],
        ['', '• Model: WT3540', ''],
        ['', '• Material: Aluminum alloy', ''],
        ['', '• Max Load Capacity: 3kg', ''],
        ['', '• Sections: 3 with quick-release locks', ''],
        ['Mobile Device (Traffic Simulation)', 'Samsung Galaxy F62', '[15]'],
        ['', '• Display: 6.7-inch Super AMOLED Plus', ''],
        ['', '• Resolution: 2400×1080 pixels', ''],
        ['', '• Processor: Exynos 9825', ''],
        ['', '• Mount: Amazon Basics Universal Phone Holder (Model: SX3540)', '']
    ]
    
    # Create figure and axis
    fig, ax = plt.subplots(figsize=(14, 8))
    ax.axis('tight')
    ax.axis('off')
    
    # Create table
    table = ax.table(
        cellText=data,
        colLabels=['Component', 'Specifications', 'Reference'],
        cellLoc='left',
        loc='center',
        colWidths=[0.25, 0.65, 0.1]
    )
    
    # Style the table
    table.auto_set_font_size(False)
    table.set_fontsize(9)
    table.scale(1, 2)
    
    # Color header
    for i in range(3):
        table[(0, i)].set_facecolor('#4CAF50')
        table[(0, i)].set_text_props(weight='bold', color='white')
    
    # Color alternating rows and highlight main categories
    for i in range(1, len(data)):
        if data[i][0]:  # Main category rows
            table[(i, 0)].set_facecolor('#E3F2FD')
            table[(i, 0)].set_text_props(weight='bold')
            table[(i, 1)].set_facecolor('#E3F2FD')
            table[(i, 2)].set_facecolor('#E3F2FD')
        elif i % 2 == 0:  # Even detail rows
            table[(i, 0)].set_facecolor('#F5F5F5')
            table[(i, 1)].set_facecolor('#F5F5F5')
            table[(i, 2)].set_facecolor('#F5F5F5')
    
    plt.title('Experimental Setup Configuration - Bench Testing Phase', 
              fontsize=14, fontweight='bold', pad=20)
    plt.tight_layout()
    plt.savefig('system_configuration_table.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # Also create text version
    df = pd.DataFrame(data, columns=['Component', 'Specifications', 'Reference'])
    return df

if __name__ == "__main__":
    print("🔄 Generating System Configuration Table...")
    df = create_system_configuration_table()
    print("\n📋 System Configuration Table:")
    print(df.to_string(index=False))
    print("✅ Table saved as 'system_configuration_table.png'")
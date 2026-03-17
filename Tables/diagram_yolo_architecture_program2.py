# diagram_yolo_architecture_fixed.py
import matplotlib.pyplot as plt
import matplotlib.patches as patches

def create_yolo_architecture():
    """Create YOLOv8 architecture diagram with proper spacing"""
    fig, ax = plt.subplots(1, 1, figsize=(14, 10))  # Increased figure size
    
    # Set background
    ax.set_facecolor('#f0f8ff')
    
    # Main container
    main_box = patches.Rectangle((2, 1), 10, 8, linewidth=2, edgecolor='black', 
                               facecolor='lightblue', alpha=0.2)
    ax.add_patch(main_box)
    ax.text(7, 9.5, 'YOLOv8 Architecture', ha='center', va='center', 
            fontsize=18, fontweight='bold', color='#2c3e50')
    
    # Architecture components with more vertical spacing
    components = [
        (4, 7.5, 6, 0.8, 'Input (640×640×3)', '#FFE0B2'),
        (4, 6.0, 6, 0.8, 'Backbone: CSPDarknet53', '#C8E6C9'),
        (4, 4.5, 6, 0.8, 'Neck: PANet + SPPF', '#B3E5FC'),
        (4, 3.0, 6, 0.8, 'Head: Anchor-Free Detection', '#E1BEE7'),
        (4, 1.5, 6, 0.8, 'Output: Bounding Boxes + Class Probabilities', '#FFCDD2')
    ]
    
    # Draw components
    for x, y, width, height, label, color in components:
        rect = patches.Rectangle((x, y), width, height, linewidth=1.5, 
                               edgecolor='black', facecolor=color, alpha=0.9)
        ax.add_patch(rect)
        ax.text(x + width/2, y + height/2, label, ha='center', va='center', 
                fontweight='bold', fontsize=11, color='#2c3e50')
    
    # Draw arrows between components with proper spacing
    arrow_start_y = [7.1, 5.6, 4.1, 2.6]  # Starting Y positions for arrows
    arrow_end_y = [6.8, 5.3, 3.8, 2.3]    # Ending Y positions for arrows
    
    for i in range(4):
        # Main arrow
        ax.annotate('', 
                   xy=(7, arrow_end_y[i]), 
                   xytext=(7, arrow_start_y[i]),
                   arrowprops=dict(arrowstyle='->', lw=3, color='#e74c3c', shrinkA=0, shrinkB=0))
        
        # Arrow symbol for clarity
        ax.text(7.5, (arrow_start_y[i] + arrow_end_y[i])/2, '↓', 
                fontsize=24, color='#e74c3c', fontweight='bold', ha='center', va='center')
    
    # Add process flow labels
    process_labels = [
        (10.5, 7.0, 'Feature Extraction'),
        (10.5, 5.5, 'Multi-scale Fusion'),
        (10.5, 4.0, 'Object Prediction'),
        (10.5, 2.5, 'Output Generation')
    ]
    
    for x, y, label in process_labels:
        ax.text(x, y, label, ha='left', va='center', 
                fontsize=9, style='italic', color='#7f8c8d')
    
    # Set limits and remove axes
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 10)
    ax.set_aspect('equal')
    ax.axis('off')
    
    # Add border for better visual
    border = patches.Rectangle((0.5, 0.5), 13, 9, linewidth=1, edgecolor='gray', 
                             facecolor='none', linestyle='--', alpha=0.5)
    ax.add_patch(border)
    
    plt.title('YOLOv8 Model Architecture Diagram', fontsize=16, fontweight='bold', pad=30)
    plt.tight_layout()
    plt.savefig('yolo_architecture_fixed.png', dpi=300, bbox_inches='tight', facecolor='#f0f8ff')
    plt.show()

if __name__ == "__main__":
    print("🔄 Generating Fixed YOLOv8 Architecture Diagram...")
    create_yolo_architecture()
    print("✅ Diagram saved as 'yolo_architecture_fixed.png'")
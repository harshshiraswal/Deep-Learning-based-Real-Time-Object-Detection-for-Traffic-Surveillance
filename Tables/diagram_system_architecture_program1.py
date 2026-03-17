# diagram_system_architecture.py
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch

def create_system_architecture():
    """Create the system architecture workflow diagram"""
    fig, ax = plt.subplots(1, 1, figsize=(14, 6))
    
    # Set the background color
    ax.set_facecolor('#f8f9fa')
    
    # Define box coordinates and sizes
    boxes = [
        (1, 4.5, 2, 1, 'Camera\nInput', '#4CAF50'),
        (4, 4.5, 2, 1, 'Preprocessing\nUnit', '#2196F3'),
        (7, 4.5, 2, 1, 'YOLOv8\nDetection', '#FF9800'),
        (10, 4.5, 2, 1, 'Postprocessing\nUnit', '#9C27B0'),
        (13, 4.5, 2, 1, 'Display\nOutput', '#E91E63')
    ]
    
    # Draw main flow boxes
    for x, y, width, height, label, color in boxes:
        # Main box
        rect = FancyBboxPatch(
            (x, y), width, height,
            boxstyle="round,pad=0.03",
            linewidth=2,
            edgecolor='black',
            facecolor=color,
            alpha=0.8
        )
        ax.add_patch(rect)
        
        # Text
        ax.text(x + width/2, y + height/2, label, 
                ha='center', va='center', fontweight='bold', 
                fontsize=10, color='white')
    
    # Draw arrows between boxes
    arrows = [
        (3, 5, 4, 5, '→'),
        (6, 5, 7, 5, '→'),
        (9, 5, 10, 5, '→'),
        (12, 5, 13, 5, '→')
    ]
    
    for x1, y1, x2, y2, arrow in arrows:
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                   arrowprops=dict(arrowstyle='->', lw=2, color='black'))
    
    # Draw vertical process lines
    process_lines = [
        (4.5, 4, 4.5, 3.5, 'Image Enhancement\nNoise Removal\nBlur Reduction'),
        (7.5, 4, 7.5, 3.5, 'Bounding Box\nRegression\nClass Confidence'),
        (10.5, 4, 10.5, 3.5, 'Bilinear\nInterpolation\nPixel Shuffler')
    ]
    
    for x, y1, x2, y2, label in process_lines:
        ax.plot([x, x], [y1, y2], 'k-', lw=2)
        ax.text(x, 3.3, label, ha='center', va='top', 
                fontsize=8, fontweight='bold', color='#333333')
    
    # Set limits and remove axes
    ax.set_xlim(0, 15)
    ax.set_ylim(2, 6)
    ax.set_aspect('equal')
    ax.axis('off')
    
    plt.title('System Architecture and Workflow', fontsize=16, fontweight='bold', pad=20)
    plt.tight_layout()
    plt.savefig('system_architecture.png', dpi=300, bbox_inches='tight', facecolor='#f8f9fa')
    plt.show()

if __name__ == "__main__":
    print("🔄 Generating System Architecture Diagram...")
    create_system_architecture()
    print("✅ Diagram saved as 'system_architecture.png'")
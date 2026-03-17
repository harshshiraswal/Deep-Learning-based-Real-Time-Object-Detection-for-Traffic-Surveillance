# diagram_field_testing.py
import matplotlib.pyplot as plt
import matplotlib.patches as patches

def create_field_testing_diagram():
    """Create field testing setup diagram"""
    fig, ax = plt.subplots(1, 1, figsize=(14, 8))  # Increased figure size
    
    # Set background
    ax.set_facecolor('#fffde7')
    
    # Larger main container
    main_box = patches.Rectangle((1, 2.5), 12, 3.5, linewidth=2, edgecolor='black', 
                               facecolor='lightyellow', alpha=0.5)
    ax.add_patch(main_box)
    
    # Field testing details
    details = [
        "Primary Equipment: MacBook Air M3 (Open Lid Position)",
        "Mounting: Car Bonnet (Hyundai i20) - Stable Horizontal Surface", 
        "Camera: Integrated 1080p FaceTime HD Camera",
        "Orientation: 45° angle toward approaching traffic",
        "Power Source: Laptop Battery (87% initial charge)",
        "Recording: Built-in Screen Recording (30 FPS)"
    ]
    
    # Add text inside box with more spacing
    for i, detail in enumerate(details):
        ax.text(7, 5.2 - i*0.5, detail, ha='center', va='center', 
                fontsize=10, fontweight='bold', color='#333333')
    
    # Add title inside box
    ax.text(7, 5.7, 'Field Testing Setup', ha='center', va='center', 
            fontsize=12, fontweight='bold', color='#d32f2f')
    
    # Set limits and remove axes
    ax.set_xlim(0, 14)
    ax.set_ylim(2, 6)
    ax.set_aspect('equal')
    ax.axis('off')
    
    plt.title('Hardware Deployment Configuration - Field Testing', 
              fontsize=14, fontweight='bold', pad=20)
    plt.tight_layout()
    plt.savefig('field_testing_diagram.png', dpi=300, bbox_inches='tight', facecolor='#fffde7')
    plt.show()

if __name__ == "__main__":
    print("🔄 Generating Field Testing Setup Diagram...")
    create_field_testing_diagram()
    print("✅ Diagram saved as 'field_testing_diagram.png'")
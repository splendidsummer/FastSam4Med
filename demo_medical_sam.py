#!/usr/bin/env python3
"""
Medical SAM Demo Script (2024-2025)
Demonstrates the latest Medical SAM implementations and capabilities
"""

import numpy as np
import matplotlib.pyplot as plt
import cv2
from PIL import Image
import torch
import requests
from io import BytesIO
import time
import json

class MedicalSAMDemo:
    def __init__(self):
        """Initialize Medical SAM demo with different model variants"""
        self.models = {}
        self.results = {}
        
    def load_medsam_model(self):
        """Load MedSAM model (simulated)"""
        print("Loading MedSAM model...")
        # In practice, you would load the actual model
        # model = MedSAM.from_pretrained("bowang-lab/medsam-vit-b")
        return "MedSAM loaded"
    
    def load_sam_med2d_model(self):
        """Load SAM-Med2D model (simulated)"""
        print("Loading SAM-Med2D model...")
        # In practice, you would load the actual model
        # model = SAMMed2D.from_pretrained("OpenGVLab/sam-med2d")
        return "SAM-Med2D loaded"
    
    def load_sam_med3d_model(self):
        """Load SAM-Med3D model (simulated)"""
        print("Loading SAM-Med3D model...")
        # In practice, you would load the actual model
        # model = SAMMed3D.from_pretrained("OpenGVLab/sam-med3d")
        return "SAM-Med3D loaded"
    
    def generate_sample_medical_image(self, modality="CT", size=(512, 512)):
        """Generate a sample medical image for demonstration"""
        if modality == "CT":
            # Simulate CT scan with different tissue densities
            image = np.random.normal(100, 30, size)
            # Add some anatomical structures
            center = (size[0]//2, size[1]//2)
            cv2.circle(image, center, 80, 150, -1)  # Simulate organ
            cv2.circle(image, center, 60, 80, -1)   # Simulate internal structure
        elif modality == "MRI":
            # Simulate MRI with different contrast
            image = np.random.normal(50, 20, size)
            # Add brain-like structures
            center = (size[0]//2, size[1]//2)
            cv2.circle(image, center, 100, 100, -1)
            cv2.circle(image, center, 70, 30, -1)
        elif modality == "X-ray":
            # Simulate X-ray with bone structures
            image = np.random.normal(120, 40, size)
            # Add bone-like structures
            cv2.line(image, (100, 100), (400, 400), 200, 10)
            cv2.line(image, (150, 150), (350, 350), 180, 8)
        
        # Normalize to 0-255
        image = np.clip(image, 0, 255).astype(np.uint8)
        return image
    
    def simulate_segmentation(self, image, prompt_type="point", prompt_data=None):
        """Simulate segmentation results for demonstration"""
        if prompt_type == "point":
            # Simulate point-based segmentation
            if prompt_data is None:
                prompt_data = [(256, 256)]  # Center point
            
            mask = np.zeros_like(image, dtype=bool)
            for point in prompt_data:
                x, y = point
                # Create a circular mask around the point
                cv2.circle(mask, (x, y), 50, True, -1)
            
        elif prompt_type == "box":
            # Simulate box-based segmentation
            if prompt_data is None:
                prompt_data = [100, 100, 400, 400]  # [x1, y1, x2, y2]
            
            x1, y1, x2, y2 = prompt_data
            mask = np.zeros_like(image, dtype=bool)
            mask[y1:y2, x1:x2] = True
            
        elif prompt_type == "text":
            # Simulate text-based segmentation
            mask = np.zeros_like(image, dtype=bool)
            # Simulate organ segmentation based on text prompt
            center = (image.shape[1]//2, image.shape[0]//2)
            cv2.circle(mask, center, 80, True, -1)
        
        return mask
    
    def calculate_metrics(self, pred_mask, gt_mask=None):
        """Calculate segmentation metrics"""
        if gt_mask is None:
            # For demo purposes, create a simulated ground truth
            gt_mask = np.zeros_like(pred_mask, dtype=bool)
            center = (pred_mask.shape[1]//2, pred_mask.shape[0]//2)
            cv2.circle(gt_mask, center, 60, True, -1)
        
        # Calculate Dice score
        intersection = np.logical_and(pred_mask, gt_mask).sum()
        union = pred_mask.sum() + gt_mask.sum()
        dice_score = 2 * intersection / union if union > 0 else 0
        
        # Calculate IoU
        iou = intersection / np.logical_or(pred_mask, gt_mask).sum() if np.logical_or(pred_mask, gt_mask).sum() > 0 else 0
        
        return {
            'dice_score': dice_score,
            'iou': iou,
            'intersection': intersection,
            'union': union
        }
    
    def visualize_results(self, image, mask, title="Medical SAM Segmentation"):
        """Visualize segmentation results"""
        fig, axes = plt.subplots(1, 3, figsize=(15, 5))
        
        # Original image
        axes[0].imshow(image, cmap='gray')
        axes[0].set_title('Original Medical Image')
        axes[0].axis('off')
        
        # Segmentation mask
        axes[1].imshow(mask, cmap='Reds', alpha=0.7)
        axes[1].set_title('Segmentation Mask')
        axes[1].axis('off')
        
        # Overlay
        overlay = image.copy()
        overlay[mask] = overlay[mask] * 0.5 + 127
        axes[2].imshow(overlay, cmap='gray')
        axes[2].set_title('Overlay')
        axes[2].axis('off')
        
        plt.suptitle(title, fontsize=16)
        plt.tight_layout()
        plt.show()
    
    def demo_2d_segmentation(self):
        """Demonstrate 2D medical image segmentation"""
        print("\n=== 2D Medical Image Segmentation Demo ===")
        
        # Generate sample medical images
        modalities = ["CT", "MRI", "X-ray"]
        
        for modality in modalities:
            print(f"\nProcessing {modality} image...")
            
            # Generate sample image
            image = self.generate_sample_medical_image(modality)
            
            # Different prompt types
            prompt_types = ["point", "box", "text"]
            
            for prompt_type in prompt_types:
                print(f"  Using {prompt_type} prompt...")
                
                # Simulate segmentation
                mask = self.simulate_segmentation(image, prompt_type)
                
                # Calculate metrics
                metrics = self.calculate_metrics(mask)
                
                print(f"    Dice Score: {metrics['dice_score']:.3f}")
                print(f"    IoU: {metrics['iou']:.3f}")
                
                # Visualize results
                title = f"{modality} - {prompt_type.capitalize()} Prompt"
                self.visualize_results(image, mask, title)
                
                time.sleep(1)  # Pause for visualization
    
    def demo_3d_segmentation(self):
        """Demonstrate 3D medical image segmentation"""
        print("\n=== 3D Medical Image Segmentation Demo ===")
        
        # Generate 3D volume
        volume_size = (64, 64, 64)
        volume = np.random.normal(100, 30, volume_size)
        
        # Add 3D structures
        center = (volume_size[0]//2, volume_size[1]//2, volume_size[2]//2)
        
        # Create spherical structure
        x, y, z = np.ogrid[:volume_size[0], :volume_size[1], :volume_size[2]]
        mask_3d = (x - center[0])**2 + (y - center[1])**2 + (z - center[2])**2 <= 20**2
        volume[mask_3d] = 150
        
        print("3D volume generated with embedded structures")
        print(f"Volume shape: {volume.shape}")
        print(f"Processing 3D segmentation...")
        
        # Simulate 3D segmentation
        seg_mask_3d = self.simulate_segmentation(volume[32, :, :], "point")  # Middle slice
        
        # Visualize middle slice
        plt.figure(figsize=(10, 5))
        
        plt.subplot(1, 2, 1)
        plt.imshow(volume[32, :, :], cmap='gray')
        plt.title('3D Volume - Middle Slice')
        plt.axis('off')
        
        plt.subplot(1, 2, 2)
        plt.imshow(seg_mask_3d, cmap='Reds', alpha=0.7)
        plt.title('3D Segmentation - Middle Slice')
        plt.axis('off')
        
        plt.suptitle('3D Medical SAM Segmentation Demo', fontsize=16)
        plt.tight_layout()
        plt.show()
    
    def demo_interactive_segmentation(self):
        """Demonstrate interactive segmentation capabilities"""
        print("\n=== Interactive Segmentation Demo ===")
        
        # Generate sample image
        image = self.generate_sample_medical_image("CT")
        
        # Simulate multiple user interactions
        interactions = [
            {"type": "point", "data": [(200, 200)], "label": "Initial click"},
            {"type": "point", "data": [(200, 200), (300, 300)], "label": "Additional points"},
            {"type": "box", "data": [150, 150, 350, 350], "label": "Box selection"},
            {"type": "text", "data": "liver", "label": "Text prompt: 'liver'"}
        ]
        
        for i, interaction in enumerate(interactions):
            print(f"Interaction {i+1}: {interaction['label']}")
            
            # Simulate segmentation
            mask = self.simulate_segmentation(image, interaction["type"], interaction["data"])
            
            # Calculate metrics
            metrics = self.calculate_metrics(mask)
            
            print(f"  Dice Score: {metrics['dice_score']:.3f}")
            
            # Visualize
            title = f"Interactive Segmentation - {interaction['label']}"
            self.visualize_results(image, mask, title)
            
            time.sleep(1)
    
    def demo_performance_comparison(self):
        """Compare performance of different Medical SAM variants"""
        print("\n=== Performance Comparison Demo ===")
        
        # Generate test image
        image = self.generate_sample_medical_image("MRI")
        
        # Simulate different model performances
        models = {
            "Original SAM": 0.65,
            "MedSAM": 0.82,
            "SAM-Med2D": 0.85,
            "SAM-Med3D": 0.88
        }
        
        results = []
        for model_name, dice_score in models.items():
            print(f"{model_name}: Dice Score = {dice_score:.3f}")
            
            # Simulate segmentation with different quality
            mask = self.simulate_segmentation(image, "point")
            
            # Adjust mask quality based on dice score
            if dice_score < 0.8:
                # Add noise to simulate lower performance
                noise = np.random.random(mask.shape) < 0.3
                mask = np.logical_xor(mask, noise)
            
            results.append({
                'model': model_name,
                'dice_score': dice_score,
                'mask': mask
            })
        
        # Visualize comparison
        fig, axes = plt.subplots(2, 2, figsize=(12, 10))
        axes = axes.flatten()
        
        for i, result in enumerate(results):
            overlay = image.copy()
            overlay[result['mask']] = overlay[result['mask']] * 0.5 + 127
            
            axes[i].imshow(overlay, cmap='gray')
            axes[i].set_title(f"{result['model']}\nDice: {result['dice_score']:.3f}")
            axes[i].axis('off')
        
        plt.suptitle('Medical SAM Performance Comparison', fontsize=16)
        plt.tight_layout()
        plt.show()
    
    def demo_clinical_workflow(self):
        """Demonstrate clinical workflow integration"""
        print("\n=== Clinical Workflow Demo ===")
        
        # Simulate clinical workflow steps
        workflow_steps = [
            "1. Load DICOM image from PACS",
            "2. Preprocess image for analysis",
            "3. Apply Medical SAM segmentation",
            "4. Validate segmentation quality",
            "5. Generate clinical report",
            "6. Store results back to PACS"
        ]
        
        for step in workflow_steps:
            print(f"  {step}")
            time.sleep(0.5)
        
        # Generate sample clinical image
        image = self.generate_sample_medical_image("CT")
        
        # Simulate segmentation
        mask = self.simulate_segmentation(image, "point")
        
        # Calculate clinical metrics
        metrics = self.calculate_metrics(mask)
        
        # Generate clinical report
        report = {
            "patient_id": "DEMO_001",
            "study_date": "2024-12-19",
            "modality": "CT",
            "segmentation_quality": "Good" if metrics['dice_score'] > 0.8 else "Fair",
            "dice_score": metrics['dice_score'],
            "processing_time": "0.5 seconds",
            "recommendations": "Segmentation completed successfully. Review recommended."
        }
        
        print(f"\nClinical Report:")
        print(json.dumps(report, indent=2))
        
        # Visualize clinical result
        self.visualize_results(image, mask, "Clinical Workflow - Medical SAM")
    
    def run_full_demo(self):
        """Run the complete Medical SAM demo"""
        print("Medical SAM Demo (2024-2025)")
        print("=" * 50)
        
        # Load models
        self.load_medsam_model()
        self.load_sam_med2d_model()
        self.load_sam_med3d_model()
        
        # Run different demos
        self.demo_2d_segmentation()
        self.demo_3d_segmentation()
        self.demo_interactive_segmentation()
        self.demo_performance_comparison()
        self.demo_clinical_workflow()
        
        print("\n" + "=" * 50)
        print("Demo completed successfully!")
        print("For real implementation, install the actual Medical SAM packages:")
        print("  pip install medsam sam-med2d sam-med3d")

def main():
    """Main function to run the demo"""
    demo = MedicalSAMDemo()
    demo.run_full_demo()

if __name__ == "__main__":
    main()
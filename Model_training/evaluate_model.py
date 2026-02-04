import torch
from torchvision import transforms, datasets
from torch.utils.data import DataLoader
from Model.CNN_model import CNN_model_fabric
from Model_training.trainer_utility import evaluate
from sklearn.metrics import confusion_matrix, classification_report, ConfusionMatrixDisplay
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

def main():
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Using device: {device}")

    # ----- Data Setup -----
    test_dir = "Data_(Fabrics)/Resized_data/val"  #  

    classes = ['burkina_faso_fabrics', 'ghana_fabrics', 'india_fabrics']
    print("Classes:", classes)

    transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.5]*3, std=[0.5]*3)
    ])

    test_dataset = datasets.ImageFolder(root=test_dir, transform=transform)
    test_loader = DataLoader(test_dataset, batch_size=32, shuffle=False)

    model = CNN_model_fabric()
    model.load_state_dict(torch.load("fabric_cnn_model.pth", map_location=device))
    model.to(device)
    model.eval()

    criterion = torch.nn.CrossEntropyLoss()
    val_loss, val_accuracy = evaluate(model, test_loader, criterion, device)
    print(f" Validation Loss: {val_loss:.4f}, Accuracy: {val_accuracy:.2f}%")

    # ----- Generate predictions -----
    all_preds = []
    all_labels = []
    with torch.no_grad():
        for images, labels in test_loader:
            images, labels = images.to(device), labels.to(device)
            outputs = model(images)
            _, preds = torch.max(outputs, 1)
            all_preds.extend(preds.cpu().numpy())
            all_labels.extend(labels.cpu().numpy())

    # ----- Confusion Matrix -----
    cm = confusion_matrix(all_labels, all_preds)
    print("\n Classification Report:")
    print(classification_report(all_labels, all_preds, target_names=classes))

    # Plot Confusion Matrix
    disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=classes)
    disp.plot(cmap=plt.cm.Blues, values_format='d')
    plt.title("Confusion_Matrix")
    plt.savefig("Confusion_Matrix.png", dpi=300)
    plt.show()

if __name__ == '__main__':
    main()


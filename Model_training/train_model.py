
import sys
import os
import torch
import torch.nn as nn
from Model.CNN_model import CNN_model_fabric
from Model_training.trainer_utility import train, plot
from Model_training.Data_loader import get_data_loaders
import sklearn
from sklearn.metrics import classification_report, confusion_matrix
import seaborn as sns
import matplotlib.pyplot as plt


def main():
    # --- Device ---
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print("Using device:", device)

    # --- Parameters ---
    train_dir = "Data_(Fabrics)/Augmented_data/Pillow_method"
    val_dir = "Data_(Fabrics)/Resized_data"

    batch_size = 32
    n_epochs = 20
    learning_rate = 1e-3

    # --- Data ---
    train_loader, val_loader, class_names = get_data_loaders(
        train_dir=train_dir,
        val_dir=val_dir,
        batch_size=batch_size
    )

    print("Classes:", class_names)

    # --- Model ---
    model = CNN_model_fabric().to(device)

    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.AdamW(
        model.parameters(),
        lr=learning_rate,
        weight_decay=1e-4
    )

    # --- Training ---
    train_losses, val_losses, train_accs, val_accs = train(
        model,
        train_loader,
        val_loader,
        optimizer,
        n_epochs,
        criterion,
        device
    )

    # --- Plots ---
    plot(train_losses, val_losses, train_accs, val_accs, title="Fabric CNN")
    
    # Save the trained model
    torch.save(model.state_dict(), "fabric_cnn_model.pth")
    print(" Model saved to fabric_cnn_model.pth")



if __name__ == "__main__":
    main()



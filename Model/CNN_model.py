import matplotlib.pyplot as plt
import numpy as np
import random

# PyTorch libraries for deep learning
import torch
import torch.nn as nn
import torch.optim as optim
import torchvision.transforms as transforms
import torchvision.datasets as datasets
from torch.utils.data import DataLoader
from torchvision.transforms import v2






#out_put channel=64->128 → 256 → 512

#Layer 1: “I see lines”
#Layer 2: “I see shapes”
#Layer 3: “I see patterns”
#Layer 4: “I see parts”
#Layer 5: “I see object structure”

class CNN_model_fabric(nn.Module):
    def __init__(self):
        super().__init__()
        self.conv1=nn.Conv2d(3,16,5,stride=1,padding=2)
        self.bn1=nn.BatchNorm2d(16)
        self.gelu1=nn.GELU()
        self.pool1=nn.AvgPool2d(kernel_size=2,stride=2)
        
        self.conv2=nn.Conv2d(16,32,5,stride=1,padding=2)
        self.bn2=nn.BatchNorm2d(32)
        self.gelu2=nn.GELU()
        self.pool2=nn.AvgPool2d(kernel_size=2,stride=2)
       
        self.conv3=nn.Conv2d(32,64,5,stride=1,padding=2)
        self.bn3=nn.BatchNorm2d(64)
        self.gelu3=nn.GELU()
        self.pool3=nn.AvgPool2d(kernel_size=2,stride=2)
        
        self.conv4=nn.Conv2d(64,128,5,stride=2,padding=2)
        self.bn4=nn.BatchNorm2d(128)
        self.gelu4=nn.GELU()
        
        self.conv5=nn.Conv2d(128,256,5,stride=2,padding=2)
        self.bn5=nn.BatchNorm2d(256)
        self.gelu5=nn.GELU()
        
        self.gap=nn.AdaptiveAvgPool2d(1)
        self.dropout=nn.Dropout(p=0.3)
        self.linear=nn.Linear(256,3)
        
    
    
    def forward(self,x):
        x=self.pool1(self.gelu1(self.bn1(self.conv1(x))))
        
        x=self.pool2(self.gelu2(self.bn2(self.conv2(x))))
        
        x=self.pool3(self.gelu3(self.bn3(self.conv3(x))))
        
        x=self.gelu4(self.bn4(self.conv4(x)))
        
        x=self.gelu5(self.bn5(self.conv5(x)))
        
        x=self.gap(x)
        x=self.dropout(x)
        x=torch.flatten(x,1)
        x=self.linear(x)
        
        
        return x
    
    
 

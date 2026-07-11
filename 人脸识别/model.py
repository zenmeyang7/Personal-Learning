
import torch.nn as nn
   

class LCNN(nn.Module):
    def __init__(self, opts):
        super(LCNN, self).__init__()

        self.conv1 = nn.Conv2d(3, 8, 3, 1, 1)
        self.conv2 = nn.Conv2d(8, 32, 3, 1, 1)
        self.conv3 = nn.Conv2d(32, 128, 3, 1, 1) 
        self.pool = nn.MaxPool2d(2, 2)
        self.relu = nn.ReLU()

        self.fc1 = nn.Linear(100352, 512)
        self.fc2 = nn.Linear(512, opts.num_classes)

    def forward(self, x):
        N, _, _, _ = x.shape

        x = self.conv1(x)
        x = self.pool(x)
        x = self.relu(x)

        x = self.conv2(x)
        x = self.pool(x)
        x = self.relu(x)

        x = self.conv3(x)
        x = self.pool(x)
        x = self.relu(x)

        x = x.view(N, -1)
        x = self.fc1(x)
        x = self.relu(x)
        x = self.fc2(x)

        return x
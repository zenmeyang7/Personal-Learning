import torch
import torch.nn as nn
import torch.optim as optim
import torchvision
import torchvision.transforms as transforms
from torchvision.datasets import ImageFolder
from torch.utils.data import DataLoader, WeightedRandomSampler
import numpy as np
from collections import Counter
import os
import matplotlib
matplotlib.use('Agg')  # 无GUI后端，只保存图片
import matplotlib.pyplot as plt
from sklearn.metrics import classification_report, confusion_matrix, precision_score, recall_score, f1_score

# ============================================
# 0. 可复现性
# ============================================
torch.manual_seed(42)
np.random.seed(42)

# 记录训练过程的指标
train_losses = []
test_losses  = []
test_accs    = []

# ============================================
# 1. 设备检测
# ============================================
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
print(f'使用设备: {device}')

# ============================================
# 2. 数据预处理与增强
# ============================================
# FER2013 图片是 48×48 灰度图，AlexNet 需要 227×227 RGB 3通道
# 训练集：加数据增强缓解过拟合和数据不平衡
train_transform = transforms.Compose([
    transforms.Grayscale(num_output_channels=3),   # 灰度 → 3通道RGB
    transforms.Resize((227, 227)),                  # AlexNet 标准输入
    transforms.RandomHorizontalFlip(),              # 随机翻转
    transforms.RandomRotation(10),                  # 随机旋转±10°
    transforms.ColorJitter(brightness=0.1, contrast=0.1),  # 轻微颜色抖动
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.5, 0.5, 0.5], std=[0.5, 0.5, 0.5])
])

test_transform = transforms.Compose([
    transforms.Grayscale(num_output_channels=3),
    transforms.Resize((227, 227)),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.5, 0.5, 0.5], std=[0.5, 0.5, 0.5])
])

# ============================================
# 3. 加载数据集
# ============================================
# ImageFolder 会自动将文件夹名映射为数字标签
train_data = ImageFolder('archive/train', transform=train_transform)
test_data  = ImageFolder('archive/test',  transform=test_transform)

print(f'类别: {train_data.classes}')
print(f'训练集: {len(train_data)} 张')
print(f'测试集: {len(test_data)} 张')

# 统计每个类别的样本数，用于加权采样（解决数据不平衡）
class_counts = Counter([label for _, label in train_data])
print(f'各类别样本数: {dict(class_counts)}')

# ============================================
# 4. 加权采样（解决：disgust 436张 vs happy 7215张）
# ============================================
# 样本权重 = 总样本数 / (类别数 × 该类样本数)
# 让少的类别被采样到的概率更高
labels = np.array([label for _, label in train_data])
class_weights = 1.0 / np.array([class_counts[i] for i in range(len(train_data.classes))])
sample_weights = class_weights[labels]
sampler = WeightedRandomSampler(
    weights=sample_weights,
    num_samples=len(sample_weights),
    replacement=True
)

train_loader = DataLoader(train_data, batch_size=64, sampler=sampler, num_workers=0)
test_loader  = DataLoader(test_data,  batch_size=64, shuffle=False, num_workers=0)

# ============================================
# 5. 加载预训练 AlexNet
# ============================================
alexnet = torchvision.models.alexnet(weights=torchvision.models.AlexNet_Weights.IMAGENET1K_V1)

# 冻结特征提取层（不训练，保留ImageNet学到的通用特征）
for param in alexnet.features.parameters():
    param.requires_grad = False

# 替换分类器：适应7分类
# AlexNet原分类器： (dropout) → 4096 → ReLU → (dropout) → 4096 → ReLU → 1000
# 改为：          (dropout) → 4096 → ReLU → (dropout) → 4096 → ReLU → 7
num_features = alexnet.classifier[6].in_features  # 原分类器最后一层输入维度=4096
alexnet.classifier[6] = nn.Linear(num_features, len(train_data.classes))

model = alexnet.to(device)
print(f'AlexNet参数量: {sum(p.numel() for p in model.parameters()):,}')

# ============================================
# 6. 损失函数、优化器
# ============================================
# 使用加权损失函数，进一步缓解数据不平衡
class_weights_tensor = torch.tensor(1.0 / np.array([class_counts[i] for i in range(len(train_data.classes))]), dtype=torch.float32).to(device)
criterion = nn.CrossEntropyLoss(weight=class_weights_tensor)

# 只训练分类器层（冻结的特征层不更新）
optimizer = optim.Adam(model.classifier.parameters(), lr=0.001, weight_decay=1e-4)

# ============================================
# 7. 训练循环
# ============================================
num_epochs = 60

for epoch in range(num_epochs):
    # --- 训练 ---
    model.train()
    train_loss = 0.0
    for images, labels in train_loader:
        images, labels = images.to(device), labels.to(device)

        optimizer.zero_grad()
        outputs = model(images)
        loss = criterion(outputs, labels)
        loss.backward()
        optimizer.step()

        train_loss += loss.item()

    avg_train_loss = train_loss / len(train_loader)

    # --- 测试 ---
    model.eval()
    test_loss = 0.0
    correct = 0
    total = 0
    all_preds = []
    all_labels = []
    with torch.no_grad():
        for images, labels in test_loader:
            images, labels = images.to(device), labels.to(device)
            outputs = model(images)
            loss = criterion(outputs, labels)
            test_loss += loss.item()
            _, predicted = torch.max(outputs, 1)
            total += labels.size(0)
            correct += (predicted == labels).sum().item()
            all_preds.extend(predicted.cpu().numpy())
            all_labels.extend(labels.cpu().numpy())

    avg_test_loss = test_loss / len(test_loader)
    accuracy = 100.0 * correct / total

    # 计算每个类别的 Precision / Recall / F1
    precision = precision_score(all_labels, all_preds, average=None, zero_division=0)
    recall    = recall_score(all_labels, all_preds, average=None, zero_division=0)
    f1        = f1_score(all_labels, all_preds, average=None, zero_division=0)

    print(f'Epoch [{epoch+1:2d}/{num_epochs}]  '
          f'Train Loss: {avg_train_loss:.4f}  '
          f'Test Loss: {avg_test_loss:.4f}  '
          f'Test Acc: {accuracy:.2f}%')
    for i, cls in enumerate(test_data.classes):
        print(f'   {cls:>8s}  Pre: {precision[i]:.3f}  Rec: {recall[i]:.3f}  F1: {f1[i]:.3f}')

    # 记录指标
    train_losses.append(avg_train_loss)
    test_losses.append(avg_test_loss)
    test_accs.append(accuracy)

# ============================================
# 8. 保存模型
# ============================================
torch.save(model.state_dict(), 'alexnet_fer2013.pth')
print(f'\n模型已保存: alexnet_fer2013.pth')

# ============================================
# 9. 最终评估：全量测试集上的详细指标 + 混淆矩阵
# ============================================
model.eval()
all_preds, all_labels = [], []
with torch.no_grad():
    for images, labels in test_loader:
        images, labels = images.to(device), labels.to(device)
        outputs = model(images)
        _, predicted = torch.max(outputs, 1)
        all_preds.extend(predicted.cpu().numpy())
        all_labels.extend(labels.cpu().numpy())

print('\n' + '='*60)
print('最终测试集评估结果')
print('='*60)

# 分类报告
print('\n分类报告:')
print(classification_report(all_labels, all_preds, target_names=test_data.classes, digits=4))

# 宏平均与加权平均
macro_f1 = f1_score(all_labels, all_preds, average='macro')
weighted_f1 = f1_score(all_labels, all_preds, average='weighted')
macro_precision = precision_score(all_labels, all_preds, average='macro')
macro_recall = recall_score(all_labels, all_preds, average='macro')
print(f'Macro平均     Pre: {macro_precision:.4f}  Rec: {macro_recall:.4f}  F1: {macro_f1:.4f}')
print(f'Weighted平均  F1: {weighted_f1:.4f}')

# ============================================
# 10. 绘制图表：Loss曲线 + Accuracy曲线 + 混淆矩阵热图
# ============================================

# 图1: Loss曲线
plt.figure(figsize=(8, 5))
plt.plot(range(1, num_epochs+1), train_losses, label='Train Loss', marker='o', markersize=3)
plt.plot(range(1, num_epochs+1), test_losses,  label='Test Loss',  marker='s', markersize=3)
plt.xlabel('Epoch')
plt.ylabel('Loss')
plt.title('Training & Test Loss')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('loss_curve.png', dpi=150)
plt.close()
print('\n已保存: loss_curve.png')

# 图2: Accuracy曲线
plt.figure(figsize=(8, 5))
plt.plot(range(1, num_epochs+1), test_accs, label='Test Accuracy', marker='s', markersize=3, color='green')
plt.xlabel('Epoch')
plt.ylabel('Accuracy (%)')
plt.title('Test Accuracy')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('accuracy_curve.png', dpi=150)
plt.close()
print('已保存: accuracy_curve.png')

# 图3: 混淆矩阵热图
cm = confusion_matrix(all_labels, all_preds)
plt.figure(figsize=(9, 8))
plt.imshow(cm, interpolation='nearest', cmap='Blues')
plt.title('Confusion Matrix')
plt.colorbar(shrink=0.75)
tick_marks = np.arange(len(test_data.classes))
plt.xticks(tick_marks, test_data.classes, rotation=45, ha='right')
plt.yticks(tick_marks, test_data.classes)

# 在格子中标注数字
thresh = cm.max() / 2.0
for i in range(cm.shape[0]):
    for j in range(cm.shape[1]):
        plt.text(j, i, format(cm[i, j], 'd'),
                 ha='center', va='center',
                 color='white' if cm[i, j] > thresh else 'black')

plt.ylabel('True Label')
plt.xlabel('Predicted Label')
plt.tight_layout()
plt.savefig('confusion_matrix.png', dpi=150)
plt.close()
print('已保存: confusion_matrix.png')

print('\n✅ 所有图表已保存到当前目录')

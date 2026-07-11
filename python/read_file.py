import os
ROOT_FILE = 'archive'
IMAGES = ('jpg','jpeg','png')
for file in os.listdir(ROOT_FILE):
    if file == 'train':
        train_count = 0
        for train_file in os.listdir(os.path.join(ROOT_FILE,file)):
            count = 0
            for train_sub_file in os.listdir(os.path.join(ROOT_FILE,file,train_file)):
                if train_sub_file.endswith(IMAGES):
                    train_count +=1
                    count+=1
            print(f'{train_file} has {count} images')
    else:
        test_count = 0
        for test_file in os.listdir(os.path.join(ROOT_FILE,file)):
            count = 0
            for test_sub_file in os.listdir(os.path.join(ROOT_FILE,file,test_file)):
                if test_sub_file.endswith(IMAGES):
                    test_count +=1
                    count+=1
            print(f'{test_file} has {count} images')
print(f'Total train images: {train_count}')
print(f'Total test images: {test_count}')
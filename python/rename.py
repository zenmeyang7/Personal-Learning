import os
ROOT_FILE = 'archive'
IMAGES = ('jpg','jpeg','png')
for file in os.listdir(ROOT_FILE):
    if file == 'train':
        for train_file in os.listdir(os.path.join(ROOT_FILE,file)):
            count = 0
            for train_subfile in sorted(os.listdir(os.path.join(ROOT_FILE,file,train_file))):
                if train_subfile.endswith(IMAGES):
                    new_name = f"{train_file}_{count+1}.jpg"
                    old_path = os.path.join(ROOT_FILE,file,train_file,train_subfile)
                    new_path = os.path.join(ROOT_FILE,file,train_file,new_name)
                    os.rename(old_path,new_path)
                    count+=1
    else:
        for test_file in os.listdir(os.path.join(ROOT_FILE,file)):
            count = 0
            for test_subfile in sorted(os.listdir(os.path.join(ROOT_FILE,file,test_file))):
                if test_subfile.endswith(IMAGES):
                    new_name = f"{test_file}_{count+1:04d}.jpg"
                    old_path = os.path.join(ROOT_FILE,file,test_file,test_subfile)
                    new_path = os.path.join(ROOT_FILE,file,test_file,new_name)
                    os.rename(old_path,new_path)
                    count+=1
        
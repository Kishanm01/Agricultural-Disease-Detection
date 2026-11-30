#import tensorflow as tf
#from keras.preprocessing.image import ImageDataGenerator
from keras.models import Sequential, Model
from keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout, BatchNormalization
#from keras.callbacks import EarlyStopping, ModelCheckpoint, ReduceLROnPlateau

# class myCnnModel(Sequential):
#     def __init__(self, img_height, img_width, num_classes):
#         super(myCnnModel, self).__init__()
#         self.stack = Sequential([
#             # 1st Convolutional Block
#             Conv2D(32, (3, 3), activation='relu', input_shape=(img_height, img_width, 3)),
#             BatchNormalization(),
            
#             # 2nd Convolutional Block
#             Conv2D(64, (3, 3), activation='relu'),
#             BatchNormalization(),
#             MaxPooling2D((2, 2)),

#             # 3rd Convolutional Block
#             Conv2D(128, (3, 3), activation='relu'),
#             BatchNormalization(),
            
#             # 4th Convolutional Block
#             Conv2D(128, (3, 3), activation='relu'),
#             BatchNormalization(),
#             MaxPooling2D((2, 2)),
            
#             # 5th Convolutional Block
#             Conv2D(256, (3, 3), activation='relu'),
#             BatchNormalization(),
            
#             # 6th Convolutional Block
#             Conv2D(256, (3, 3), activation='relu'),
#             BatchNormalization(),
#             MaxPooling2D((2, 2)),

#             # 7th Convolutional Block
#             Conv2D(512, (3, 3), activation='relu'),
#             BatchNormalization(),

#             # 8th Convolutional Block
#             Conv2D(512, (3, 3), activation='relu'),
#             BatchNormalization(),
#             MaxPooling2D((2, 2)),

#             # Flatten Layer
#             Flatten(),

#             # Dense Layers
#             Dense(512, activation='relu'),
#             Dropout(0.5),
#             Dense(num_classes, activation='softmax')  # Update to 10 classes for tomatoes
#         ])

def myCnnModel(img_width,img_height, num_classes):
    myModel = Sequential([
        # 1st Convolutional Block
        Conv2D(32, (3, 3), activation='relu', input_shape=(img_height, img_width, 3)),
        BatchNormalization(),
        
        # 2nd Convolutional Block
        Conv2D(64, (3, 3), activation='relu'),
        BatchNormalization(),
        MaxPooling2D((2, 2)),

        # 3rd Convolutional Block
        Conv2D(128, (3, 3), activation='relu'),
        BatchNormalization(),
        
        # 4th Convolutional Block
        Conv2D(128, (3, 3), activation='relu'),
        BatchNormalization(),
        MaxPooling2D((2, 2)),
        
        # 5th Convolutional Block
        Conv2D(256, (3, 3), activation='relu'),
        BatchNormalization(),
        
        # 6th Convolutional Block
        Conv2D(256, (3, 3), activation='relu'),
        BatchNormalization(),
        MaxPooling2D((2, 2)),

        # 7th Convolutional Block
        Conv2D(512, (3, 3), activation='relu'),
        BatchNormalization(),

        # 8th Convolutional Block
        Conv2D(512, (3, 3), activation='relu'),
        BatchNormalization(),
        MaxPooling2D((2, 2)),

        # Flatten Layer
        Flatten(),

        # Dense Layers
        Dense(512, activation='relu'),
        Dropout(0.5),
        Dense(num_classes, activation='softmax')  # Update to 10 classes for tomatoes
    ])
    return myModel

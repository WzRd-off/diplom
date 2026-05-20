from tensorflow.keras.datasets import fashion_mnist
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout
from tensorflow.keras import utils
from tensorflow.keras.preprocessing import image
from tensorflow.keras.models import load_model
import numpy as np
import tensorflow as tf
from tensorflow import keras
import numpy as np
import matplotlib.pyplot as plt
import subprocess
import shlex
import matplotlib.pyplot as plt
data = keras.datasets.fashion_mnist
(train_images, train_labels), (test_images, test_labels) = data.load_data()

class_names = ['T-shirt/top', 'Trouser', 'Pullover', 'Dress', 'Coat',
               'Sandal', 'Shirt', 'Sneaker', 'Bag', 'Ankle boot']

# Scaling de la valeur des pixels de chaque image (initialement compris entre 0 et 255 )
train_images = train_images / 255.0
test_images = test_images / 255.0

# ------------------  Data et première visualisation
# print ("Dimensions train_images: {}, Dimensions train_labels: {}".format(len(train_images), len(train_labels)))
# print ("Dimensions test_images: {}, Dimensions test_labels: {}".format(len(test_images), len(test_labels)))
# print (train_images[0].shape)  # Array 28 x 28
# print (train_images[0])

# ----------------- On peut afficher les images (initialement pixels compris entre 0 et 250)
#plt.figure()
#plt.imshow(train_images[0]) # or plt.imshow(train_images[0], cmap = plt.cm.binary)
#plt.colorbar()
#plt.grid(False)
#lt.show()

#------------------ On affiche les 25 premières images
#plt.figure(figsize=(10,10))
#for i in range(25):
#    plt.subplot(5,5,i+1)
#    plt.xticks([])
#    plt.yticks([])
#    plt.grid(False)
#    plt.imshow(test_images[i], cmap=plt.cm.binary)
#    plt.xlabel(class_names[test_labels[i]])
#plt.show()

# On construit le modèle (Sequential: Linear stack of layers)
model = keras.Sequential([
    keras.layers.Flatten(input_shape=(28,28)),  # Input => This layer has no parameters to learn; it only reformats the data.
    keras.layers.Dense(128, activation=tf.nn.relu),
    keras.layers.Dense(10, activation="softmax")  # Output => returns an array of 10 probability scores that sum to 1.
])

# Before the model is ready for training, it needs a few more settings
model.compile(optimizer=tf.train.AdamOptimizer(), loss='sparse_categorical_crossentropy', metrics=['accuracy'])

# On fit (et on peut tester sur le jeu de test ou prédire un nouvel élement)
model.fit(train_images, train_labels, epochs=40, validation_split=0.33)

#test_loss, test_acc = model.evaluate(test_images,  test_labels, verbose=2)
#print('\nTest accuracy:', test_acc)

prediction = model.predict(test_images)

# for i in range (5):
#     plt.grid(False)
#     plt.imshow(test_images[i], cmap=plt.cm.binary)
#     plt.xlabel("Actual: " + class_names[test_labels[i]])
#     plt.title("Predicted: " + class_names[np.argmax(prediction[i])])  # retourne un array avec la proba pour les 10 classes => argmax ressort la proba max
#     plt.show()

# Pour prédire un unqiue élément, on ne peut pas le passer directement
# Tf est contruit pour prédire un enemble
# Add the image to a batch where it's the only member.

img = test_images[15] # On choisit une image  => shape (28 , 28)
img = (np.expand_dims(img,0))  # shape (1, 28,28)

predictions_single = model.predict(img)

print ("Actual: " + class_names[test_labels[15]])
print("Predicted: "+ class_names[np.argmax(predictions_single)])




# scores = model.evaluate(x_test, y_test, verbose=1)
#
# print("Доля верных ответов на тестовых данных, в процентах:", round(scores[1] * 100, 4))

# Сохранение Модели неироннои сети
model.save('fashion_mnist_dense_122.h5')

# Загрузка неироннои сети
# model = load_model('fashion_mnist_dense.h5')
# prediction = model.predict(x_test)


# # Распознование
#
# n_rec = 496
#
# # Меняем его раззмерность
# x = x_test[n_rec]
# x = np.expand_dims(x, axis=0)
#
#
# # запускаем расспознование
# prediction = model.predict(x, batch_size=200)
# print(prediction)
#
# #  преобразуем
# prediction = np.argmax(prediction[0])
# print("Номер класса:", prediction)
# print("Название класса:", classes[prediction])
#
# # правильныи ответ
# label = np.argmax(y_test[0])
# print("Номер класса:", label)
# print("Название класса:", classes[label])


# # Загрузка своеи картинки
# img_path = 'tshirt.jpg'
# img = image.load_img(img_path, target_size=(28, 28), color_mode = "grayscale")
# # Преобразуем картинку в массив
# x = image.img_to_array(img)
# # Меняем форму массива в плоский вектор
# x = x.reshape(1, 784)
# # Инвертируем изображение
# x = 255 - x
# # Нормализуем изображение
# x /= 255
# prediction = model.predict(x)
# print(prediction)
# prediction = np.argmax(prediction)
# print("Номер класса:", prediction)
# print("Название класса:", classes[prediction])
# Select and hold Alt + shift + A for commenting and uncommenting


""" Basic Casting Functions
int(): Converts compatible values to an integer.
float(): Transforms values into floating-point numbers.
str(): Converts any data type into a string. """

""" s = "10"  
n = int(s) 
cnt = 5
f = float(cnt)  
age = 25
s2 = str(age)  

print(n)  
print(f)  
print(s2)   """

#---------------------------------------------

""" Getting the Type of Variable
In Python, we can determine the type of a variable using the type() function. This built-in function returns the type of the object passed to it. """


""" n = 42
f = 3.14
s = "Hello, World!"
li = [1, 2, 3]
d = {'key': 'value'}
bool = True

print(type(n))   
print(type(f)) 
print(type(s))   
print(type(li))     
print(type(d))     
print(type(bool))   """

#---------------------------------------------
# Upgrading pip
#python -m pip install --upgrade pip --user

#---------------------------------------------

#print("Hello, world!")

#---------------------------------------------

""" a = 10
b = 20
sum = a + b
print("Sum:", sum) """

#---------------------------------------------

""" name = input("Enter your name: ")
print("Hello, " + name + "!") """

#---------------------------------------------

""" age = int(input("Enter your age: "))
if age >= 18:
    print("You are an adult.")
else:
    print("You are not an adult.") """

#---------------------------------------------

""" for i in range(5):
    print("Iteration", i) """

#---------------------------------------------

""" count = 0
while count < 5:
    print("Count:", count)
    count += 1 """

#---------------------------------------------

""" def greet(name):
    print("Hello, " + name + "!")

greet("Ali") """

#---------------------------------------------

""" fruits = ["apple", "banana", "cherry"]
print(fruits[1]) """ 

#---------------------------------------------

""" fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit) """

#---------------------------------------------

""" person = {"name": "Ali", "age": 25, "city": "Tehran"}
print(person["name"]) """

#---------------------------------------------

""" numbers = [1, 2, 3, 4, 5]
squares = [x**2 for x in numbers]
print(squares) """

#---------------------------------------------

""" double = lambda x: x * 2
print(double(3)) """

#---------------------------------------------

""" with open("a.txt", "w") as file:
    file.write("Hello, file dddddddddddddd!")

with open("a.txt", "r") as file:
    content = file.read()
    print(content) """

#---------------------------------------------

""" try:
    number = int(input("Enter a number: "))
    print("Your number:", number)
except ValueError:
    print("Invalid input! Please enter a number.") """

#---------------------------------------------

""" class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        print("Hello, my name is " + self.name)

person1 = Person("Ali", 25)
person1.greet() """

#---------------------------------------------

""" class Math:
    @staticmethod
    def add(a, b):
        return a + b
    def divide(a, b):
        return a / b

print(Math.divide(5, 3)) """

#---------------------------------------------

""" import math
print(math.sqrt(16)) """

#---------------------------------------------

""" import random
print(random.randint(1, 10)) """

#---------------------------------------------

""" from datetime import datetime
now = datetime.now()
print("Current date and time:", now) """

#---------------------------------------------

""" rows = 5
for i in range(1, rows + 1):
    print("*" * i) """

#---------------------------------------------

""" def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)

print(factorial(5))  # Output: 120 """

#---------------------------------------------

# install panda as a dependency

#*# pip install pandas

""" import pandas as pd

data = {
    "Name": ["Ali", "Sara", "John"],
    "Age": [25, 30, 22]
}
df = pd.DataFrame(data)
print(df) """

# Output
""" Name   Age
0   Ali    25
1   Sara   30
2   John   22 """

#---------------------------------------------

# install matplotlib as a dependency

# pip install matplotlib

""" import matplotlib.pyplot as plt

x = [1, 2, 3, 4]
y = [10, 20, 25, 30]

plt.plot(x, y)
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("Simple Line Plot")
plt.show() """

#---------------------------------------------

""" numbers = [1, 2, 3, 4, 5]

squared = list(map(lambda x: x**2, numbers))
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

print("Squared:", squared)
print("Even numbers:", even_numbers) """

#---------------------------------------------

""" import random

random_list = [random.randint(1, 100) for _ in range(10)]
print(random_list) """

#---------------------------------------------

""" import json

data = {"name": "Ali", "age": 25, "city": "Tehran"}
json_data = json.dumps(data)
print(json_data)

parsed_data = json.loads(json_data)
print(parsed_data["name"]) """

#---------------------------------------------

""" import csv

# نوشتن داده‌ها به فایل CSV
with open("data.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Name", "Age", "City"])
    writer.writerow(["Ali", 25, "Tehran"])

# خواندن داده‌ها از فایل CSV
with open("data.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)
 """
#---------------------------------------------

""" text = "Python is fun and Python is powerful"
word_count = {}

for word in text.split():
    word_count[word] = word_count.get(word, 0) + 1

print(word_count) """

#---------------------------------------------

""" import zipfile

# فشرده‌سازی فایل‌ها
with zipfile.ZipFile("files.zip", "w") as zipf:
    zipf.write("example.txt")

# استخراج فایل‌های فشرده
with zipfile.ZipFile("files.zip", "r") as zipf:
    zipf.extractall("extracted") """

#---------------------------------------------

""" def my_decorator(func):
    def wrapper():
        print("Something is happening before the function is called.")
        func()
        print("Something is happening after the function is called.")
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")

say_hello() """

#---------------------------------------------
# Machaine Learning
#---------------------------------------------
#400MB# pip install tensorflow      or     pip install --user tensorflow

#========== Example 1 =========#

""" import tensorflow as tf
import numpy as np
import matplotlib.pyplot as plt

# Step 1: Create a dataset
# y = 3x + 2 + noise
x_train = np.linspace(-1, 1, 100)  # 100 data points between -1 and 1
y_train = 3 * x_train + 2 + np.random.normal(0, 0.1, size=x_train.shape)  # Adding some noise

# Step 2: Build a simple linear regression model
model = tf.keras.Sequential([
    tf.keras.layers.Dense(units=1, input_shape=[1])  # One neuron, input shape is 1-dimensional
])

# Step 3: Compile the model
model.compile(optimizer='sgd', loss='mean_squared_error')

# Step 4: Train the model
print("Training the model...")
history = model.fit(x_train, y_train, epochs=100, verbose=0)  # Train for 100 epochs

# Step 5: Make predictions
x_test = np.array([-1.0, 0.0, 1.0])  # Test data
y_pred = model.predict(x_test)

print("\nPredictions:")
for i in range(len(x_test)):
    print(f"x = {x_test[i]}, predicted y = {y_pred[i][0]:.2f}")

# Step 6: Plot the results
plt.scatter(x_train, y_train, label="Training Data")
plt.plot(x_train, model.predict(x_train), color='red', label="Model Prediction")
plt.title("Linear Regression with TensorFlow")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.show() """

#----------1st RUN-------------
""" Training the model...
1/1 ━━━━━━━━━━━━━━━━━━━━ 0s 46ms/step

Predictions:
x = -1.0, predicted y = -0.92
x = 0.0, predicted y = 2.01
x = 1.0, predicted y = 4.94
4/4 ━━━━━━━━━━━━━━━━━━━━ 0s 7ms/step  """


#----------2nd RUN-------------
""" Training the model...
1/1 ━━━━━━━━━━━━━━━━━━━━ 0s 69ms/step

Predictions:
x = -1.0, predicted y = -0.74
x = 0.0, predicted y = 2.01
x = 1.0, predicted y = 4.76
4/4 ━━━━━━━━━━━━━━━━━━━━ 0s 9ms/step  """


#========== Example 2 =========#

""" import tensorflow as tf
import numpy as np
import matplotlib.pyplot as plt

# Step 1: Create a dataset (Distance vs Cost)
# Simulating ride costs: y = 3x + 2 + noise
x_train = np.linspace(-1, 1, 100)  # 100 data points representing distances in km
y_train = 3 * x_train + 2 + np.random.normal(0, 0.1, size=x_train.shape)  # Adding noise to simulate real-world variation

# Step 2: Build a simple linear regression model
model = tf.keras.Sequential([
    tf.keras.layers.Dense(units=1, input_shape=[1])  # One neuron for linear output, input is distance (1D)
])

# Step 3: Compile the model (using SGD optimizer and MSE loss)
model.compile(optimizer='sgd', loss='mean_squared_error')

# Step 4: Train the model
print("Training the model...")
history = model.fit(x_train, y_train, epochs=100, verbose=0)  # Train for 100 epochs

# Step 5: Make predictions for specific distances
x_test = np.array([-1.0, 0.0, 1.0])  # Distances in km
y_pred = model.predict(x_test)

print("\nPredictions:")
for i in range(len(x_test)):
    print(f"x = {x_test[i]} km, predicted cost = {y_pred[i][0]:.2f} Dollar")

# Step 6: Plot the results (actual data vs model prediction)
plt.scatter(x_train, y_train, label="Ride Cost Data")
plt.plot(x_train, model.predict(x_train), color='red', label="Model Prediction")
plt.title("Predicting Ride Cost Based on Distance")
plt.xlabel("Distance (km)")
plt.ylabel("Cost (currency units)")
plt.legend()
plt.show() """

#----------1st RUN-------------
""" Predictions:
x = -1.0 km, predicted cost = -0.77 Dollar
x = 0.0 km, predicted cost = 2.01 Dollar
x = 1.0 km, predicted cost = 4.79 Dollar
4/4 ━━━━━━━━━━━━━━━━━━━━ 0s 9ms/step  """

#========== Example 3 =========#

""" 
import json
import numpy as np
import tensorflow as tf
import matplotlib.pyplot as plt

# Step 1: Load the JSON file
with open('ride_data.json', 'r') as file:  # Replace 'ride_data.json' with your actual file path
    data = json.load(file)

# Step 2: Extract distance and cost values
x_train = np.array(data['distance'])  # Convert to NumPy array
y_train = np.array(data['cost'])

# Step 3: Build a simple linear regression model
model = tf.keras.Sequential([
    tf.keras.layers.Dense(units=1, input_shape=[1])
])

# Step 4: Compile the model
model.compile(optimizer='sgd', loss='mean_squared_error')

# Step 5: Train the model
print("Training the model...")
history = model.fit(x_train, y_train, epochs=100, verbose=0)

# Step 6: Make predictions
x_test = np.array([0.0, 1.0, 2.0, 3.0])
y_pred = model.predict(x_test)

print("\nPredictions:")
for i in range(len(x_test)):
    print(f"x = {x_test[i]} km, predicted cost = {y_pred[i][0]:.2f} currency units")

# Step 7: Plot the results
plt.scatter(x_train, y_train, label="Ride Cost Data")
plt.plot(x_train, model.predict(x_train), color='red', label="Model Prediction")
plt.title("Predicting Ride Cost Based on Distance")
plt.xlabel("Distance (km)")
plt.ylabel("Cost (currency units)")
plt.legend()
plt.show() """

#----------1st RUN ex3-------------

""" Training the model...
1/1 ━━━━━━━━━━━━━━━━━━━━ 0s 50ms/step

Predictions:
x = 0.0 km, predicted cost = 1.94 currency units
x = 1.0 km, predicted cost = 4.97 currency units
x = 2.0 km, predicted cost = 8.00 currency units
x = 3.0 km, predicted cost = 11.03 currency units
1/1 ━━━━━━━━━━━━━━━━━━━━ 0s 39ms/step """


#=============================================================#
#                         AI                                  #
#=============================================================#

#========== AI Example 1: Chatbot =========#

""" import json
import numpy as np
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Step 1: Load the conversation data from the JSON file
with open('chat_data.json', 'r') as file:
    data = json.load(file)

conversations = data['conversations']
inputs = [conv['input'] for conv in conversations]
responses = [conv['response'] for conv in conversations]

# Step 2: Vectorize the inputs using Bag-of-Words
vectorizer = CountVectorizer().fit(inputs)
input_vectors = vectorizer.transform(inputs)

# Step 3: Function to find the best response using cosine similarity
def get_response(user_input):
    user_vector = vectorizer.transform([user_input])  # Vectorize user input
    similarities = cosine_similarity(user_vector, input_vectors)  # Compute cosine similarity
    best_match_index = np.argmax(similarities)  # Find the closest match
    best_match_score = similarities[0, best_match_index]
    
    if best_match_score > 0.3:  # Threshold for matching
        return responses[best_match_index]
    else:
        return "Sorry, I don't understand that."

# Step 4: Chat loop
print("Simple AI Chatbot: Hi! You can start chatting with me. Type 'bye' to exit.")
while True:
    user_input = input("You: ").lower()
    if user_input == 'bye':
        print("Simple AI Chatbot: Goodbye!")
        break
    response = get_response(user_input)
    print(f"Simple AI Chatbot: {response}")
 """
#----------1st chatbot ex1-------------

""" Simple AI Chatbot: Hi! You can start chatting with me. Type 'bye' to exit.
You: hello
Simple AI Chatbot: Hi there! How can I help you?
You: what
Simple AI Chatbot: I am a simple chatbot created to assist you.
You: what
Simple AI Chatbot: I am a simple chatbot created to assist you.
You: g
Simple AI Chatbot: Sorry, I don't understand that.
You: is
Simple AI Chatbot: I am a simple chatbot created to assist you.
You: how are you
Simple AI Chatbot: I'm just a program, but I'm doing well!
You: what is your name
Simple AI Chatbot: I am a simple chatbot created to assist you.
You: bye
Simple AI Chatbot: Goodbye! """


#========== AI Example 2:Argument mining =========#
""" 
import json
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import StratifiedShuffleSplit
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report

# Step 1: Load the dataset
with open('argument_data.json', 'r') as file:
    data = json.load(file)

texts = [item['text'] for item in data['data']]
labels = [item['label'] for item in data['data']]

# Step 2: Convert labels to numerical format
label_map = {"claim": 0, "premise": 1, "neither": 2}
y = np.array([label_map[label] for label in labels])

# Step 3: Vectorize the text data using TF-IDF with n-grams
vectorizer = TfidfVectorizer(ngram_range=(1, 2))
X = vectorizer.fit_transform(texts)

# Step 4: Stratified splitting with fixed test_size
splitter = StratifiedShuffleSplit(n_splits=1, test_size=3, random_state=42)
for train_index, test_index in splitter.split(X, y):
    X_train, X_test = X[train_index], X[test_index]
    y_train, y_test = y[train_index], y[test_index]

# Step 5: Train a Naive Bayes classifier
model = MultinomialNB()
model.fit(X_train, y_train)

# Step 6: Predict and evaluate
y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=label_map.keys(), labels=[0, 1, 2]))

# Step 7: Function to classify new sentences
def classify_sentence(sentence):
    vector = vectorizer.transform([sentence])
    prediction = model.predict(vector)[0]
    for label, num in label_map.items():
        if num == prediction:
            return label

# Step 8: Test the classifier
print("\nTest the classifier:")
while True:
    user_input = input("Enter a sentence (or 'exit' to quit): ")
    if user_input.lower() == 'exit':
        break
    print(f"Classification: {classify_sentence(user_input)}")
 """


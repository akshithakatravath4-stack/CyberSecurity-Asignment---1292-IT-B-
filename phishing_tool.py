import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Improved dataset
data = {
    "email": [
        "Win money now click here",
        "Urgent login to your bank account",
        "Verify your account now",
        "Your account is hacked click here",
        "Click this link to reset password",
        "Congratulations you won prize claim now",
        "Limited offer click now",
        "Update your bank details immediately",
        "Meeting tomorrow",
        "Project discussion at 5 pm",
        "Hello how are you",
        "Lunch tomorrow?",
        "See you in class",
        "Assignment submission deadline"
    ],
    "label": [1,1,1,1,1,1,1,1,0,0,0,0,0,0]
}

# Convert to DataFrame
df = pd.DataFrame(data)

# Convert text → numbers
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df["email"])
y = df["label"]

# Train model
model = LogisticRegression()
model.fit(X, y)

# User input
print("Enter Email / Message:")
user_input = input()

# Transform input
input_data = vectorizer.transform([user_input])

# Predict
prediction = model.predict(input_data)

# Output
if prediction[0] == 1:
    print("\n⚠️ Phishing Email Detected")
else:
    print("\n✅ Safe Email")
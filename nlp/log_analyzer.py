from sklearn.feature_extraction.text import TfidfVectorizer

# Simulated system logs
logs = [
    "Machine overheating detected in zone A",
    "High vibration observed on machine 4",
    "Autonomous route blocked due to obstacle",
    "Normal production operation",
    "Maintenance required for machine 2"
]

# Convert text logs into numerical features
vectorizer = TfidfVectorizer(stop_words="english")
features = vectorizer.fit_transform(logs)

print("✅ NLP log analysis completed")
print("📊 Feature matrix shape:", features.shape)
print("🔤 Vocabulary:", vectorizer.get_feature_names_out())

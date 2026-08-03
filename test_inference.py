from ml.inference import SmileClassifier

classifier = SmileClassifier()

result = classifier.predict("dataset/test/Aaron_Guiel_0001.jpg")

print(result)
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

df = pd.read_csv("dataset.csv")

#print(df.head())
#print(df.shape)
#print(df.info())
#print(df.isnull().sum())
#print(df.head())

skill1 = input("Enter Skill 1: ")
skill2 = input("Enter Skill 2: ")
skill3 = input("Enter Skill 3: ")

user_input = skill1 + ", " + skill2 + ", " + skill3
print("Your skills are " + user_input)


all_skills = df["Skills"].tolist()    
all_skills.append(user_input)        

vectorizer = TfidfVectorizer()  
tfidf_matrix = vectorizer.fit_transform(all_skills) 

similarity = cosine_similarity(tfidf_matrix[-1], tfidf_matrix[:-1])  

df["Similarity"] = similarity.flatten()  
recommendations = df.sort_values(by = "Similarity", ascending = False)

print("\nTop 5 Recommended Careers\n")
print(recommendations[["Job_Role", "Similarity"]].head(5))
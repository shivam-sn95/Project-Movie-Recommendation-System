import pandas as pd     # to read file we use pandas
import sqlite3      # to convert excel into db we use sqlite3

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def recommend(movie):

    # read the db
    conn = sqlite3.connect("movies.db")

    df = pd.read_sql("SELECT * FROM movies", conn)      # now all db is in pandas

    #combine features
    df["combined"] = (
        df["genre"].fillna("") +    # fillna("") is used to replace every missing value(NaN) with an empty string
        " " +
        df["director"].fillna("") 
    )

    #convert text into numbers
    tfidf = TfidfVectorizer()

    matrix = tfidf.fit_transform(df["combined"])

    #calculate similarity
    similarity = cosine_similarity(matrix)

    # #find user movie
    # movie = input("enter movie name: ").strip().lower()     #strip() removes extra space

    matches = df[
        df["name"].str.lower().str.contains(movie, na=False)
    ]

    if matches.empty:
        return []
    
    index = matches.index[0]

    #get similarity scores
    scores = list(enumerate(similarity[index]))

    #sort movies
    scores = sorted(        #sorted() is a built in python function used to sort a list
        scores,             #value in scores are needed to be sorted
        key = lambda x: x[1],   #key parameter tells which value should i use for sorting
                                #lambda x: x[1] takes one tuple at a time (scores = [(0,0.32),(1,1.00),(2,0.95)] ) so firt tuple will be x = (0,0.32) and x[1] returns (0.32) only which is movie score
        reverse = True      #gives list from largest -> smallest
    )

    #skip the first movie(movie itself)
    top5 = scores[1:6]

    recommendations = []

    #print recommendations
    for i in top5:
        recommendations.append(df.iloc[i[0]]["name"])   #iloc means integer location it selects a row using its position number

    conn.close()

    return recommendations
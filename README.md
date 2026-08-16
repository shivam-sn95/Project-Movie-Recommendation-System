Project - Movie Recommendation System

A Movie Recommendation System that provides **5 relatable movies** by calculating similarity based on **Genre** and **Director** data from the database.  
When a user searches for a movie:
- If the movie exists in the database → the system displays its details along with 5 recommended movies.  
- If the movie does not exist → the system suggests 5 similar movies based on genre and director information.


Features
- Search movies by name.
- Display movie details (Name, Rating, Runtime, Genre, Plot, Director).
- Recommend 5 similar movies using **TF-IDF Vectorization** and **Cosine Similarity**.
- Integrated with **SQLite Database** for efficient storage and queries.
- User-friendly **Flask Web Interface**.


Tech Stack
- **Python** (Flask, Pandas, Scikit-learn, SQLite3)
- **HTML/CSS** (Frontend templates)
- **SQLite Database** (Movie storage)
- **Machine Learning** (TF-IDF + Cosine Similarity for recommendations)

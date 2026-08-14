# AI Movie Recommendation System

## Project Overview

The AI Movie Recommendation System is a simple rule-based recommendation system built with Python and Pandas.

The system asks the user to select their favorite genre, preferred language, and preferred mood. It then compares these preferences with the information stored in a movie dataset and calculates a match score for each movie.

Movies with the highest scores are recommended to the user.

## Features

* User preference input
* Genre matching
* Language matching
* Mood matching
* Movie match scoring
* Strong and good recommendation labels
* Displays a maximum of 5 recommendations
* Uses a CSV dataset
* Built with Python and Pandas

## How the Recommendation Works

Each movie can receive a maximum of 3 points.

| Preference       | Points |
| ---------------- | -----: |
| Genre matches    |     +1 |
| Language matches |     +1 |
| Mood matches     |     +1 |

The recommendation system uses the following rules:

* **3/3** = Strong Recommendation
* **2/3** = Good Recommendation
* **Less than 2/3** = Not displayed

## Technologies Used

* Python
* Pandas
* CSV Dataset

## Project Structure

```text
AI-Movie-Recommendation-System/
│
├── data/
│   └── movies.csv
├── screenshots/
│   └── recommendation-output.png
│
├── recommendation.py
│
├── requirements.txt
│
└── README.md
```

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Open the project folder:

```bash
cd AI-Movie-Recommendation-System
```

Install the required Python library:

```bash
pip install -r requirements.txt
```

## How to Run

Run the recommendation system with:

```bash
python recommendation.py
```

The program will ask you to enter:

1. Favorite genre
2. Preferred language
3. Preferred mood

### Example

```text
Choose your preferences:

Favorite genre (Sci-Fi, Romance, Comedy, Horror, Thriller, Fantasy): Horror
Preferred language (English, Korean, Japanese): English
Preferred mood (Exciting, Romantic, Funny, Scary, Relaxing): Scary
```

Example recommendation:

```text
Movie: The Conjuring
Genre: Horror
Language: English
Mood: Scary
Match Score: 3/3
Recommendation: Strong Recommendation
```

## AI Approach

This project uses a **rule-based AI approach**.

It does not use machine learning. Instead, it uses predefined rules to compare user preferences with movie attributes and calculate a recommendation score.

## Future Improvements

Possible improvements include:

* Add more movies to the dataset
* Add movie ratings
* Add release year
* Add multiple genre support
* Build a graphical user interface
* Create a web application
* Use machine learning for personalized recommendations
* Add a movie search feature

## Author

Salma Moha

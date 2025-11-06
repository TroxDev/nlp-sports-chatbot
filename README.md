# SportsBot: A Smart NLP Chatbot

## Overview

SportsBot is an intelligent command-line chatbot built with Python that provides information on sports players. It leverages Natural Language Processing (NLP) techniques to understand user queries and integrates with a live external API to provide real-time, dynamic data, rather than relying on a static knowledge base.

---

## Features

*   **Intelligent Intent Recognition:** Instead of simple keyword matching, the bot uses **TF-IDF Vectorization** and **Cosine Similarity** to find the most likely intent behind a user's question.
*   **Dynamic API Integration:** Connects to TheSportsDB API to fetch live, up-to-date information about professional athletes.
*   **Smart Entity Extraction:** Uses NLTK's **Part-of-Speech (POS) tagging** to identify player names (Proper Nouns) anywhere in a sentence, allowing for more natural user questions.
*   **Robust & Defensive Design:** Safely handles missing data from the API and potential network errors without crashing.

---

## Technologies Used

*   **Backend:** Python
*   **NLP Libraries:**
    *   NLTK (Natural Language Toolkit) for tokenization, lemmatization, and POS-tagging.
    *   Scikit-learn for TF-IDF implementation.
*   **API Interaction:** Requests library.

---

## How to Run This Project

### Prerequisites

*   Python 3.7+
*   pip (Python package installer)

### Setup & Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/YourUsername/YourRepoName.git
    cd YourRepoName
    ```

2.  **Create a virtual environment (recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows use `venv\Scripts\activate`
    ```

3.  **Install the required dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the chatbot:**
    ```bash
    python main.py
    ```

---

## Acknowledgements

This project was developed with guidance and foundational code provided by Google's Gemini. The step-by-step process helped in structuring the code and implementing advanced NLP concepts.
# chatbot.py

import json
import random
import nltk
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import requests  # <-- NEW IMPORT

nltk.download('punkt', quiet=True)
nltk.download('wordnet', quiet=True)

class Chatbot:
    def __init__(self, intents_file, confidence_threshold=0.5):
        self.lemmatizer = WordNetLemmatizer()
        with open(intents_file, 'r', encoding='utf-8') as f:
            self.intents = json.load(f)

        self.confidence_threshold = confidence_threshold
        
        self.patterns = []
        self.pattern_tags = []
        for intent in self.intents['intents']:
            for pattern in intent['patterns']:
                self.patterns.append(pattern)
                self.pattern_tags.append(intent['tag'])

        self.vectorizer = TfidfVectorizer(tokenizer=self._clean_sentence)
        self.tfidf_matrix = self.vectorizer.fit_transform(self.patterns)

    def _clean_sentence(self, sentence):
        tokens = nltk.word_tokenize(sentence)
        return [self.lemmatizer.lemmatize(w) for w in tokens]

    # --- NEW HELPER METHOD FOR API CALLS ---
    # --- NEW HELPER METHOD FOR API CALLS (ROBUST VERSION) ---
    def _fetch_player_info(self, player_name):
        """
        Fetches player information from TheSportsDB API safely.
        """
        url = f"https://www.thesportsdb.com/api/v1/json/3/searchplayers.php?p={player_name}"
        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()
            
            if data and data.get('player'):
                player_data = data['player'][0]
                
                # --- Safely get each piece of data using .get() ---
                name = player_data.get('strPlayer')
                team = player_data.get('strTeam')
                position = player_data.get('strPosition')
                sport = player_data.get('strSport')
                birth_location = player_data.get('strBirthLocation')

                # --- Dynamically build the response string ---
                # Start with the name, which should always exist if the player is found.
                info_parts = [f"{name} is a professional athlete."]
                
                # Add other details only if they exist.
                if position and team:
                    info_parts.append(f"They play as a {position} for {team}.")
                elif position:
                    info_parts.append(f"They play as a {position}.")
                elif team:
                    info_parts.append(f"They play for {team}.")

                if sport:
                    info_parts.append(f"Their main sport is {sport}.")
                
                if birth_location:
                    info_parts.append(f"They were born in {birth_location}.")
                
                # Join all the available parts into a single response.
                return " ".join(info_parts)
            else:
                return f"Sorry, I couldn't find any information on a player named {player_name}."

        except requests.exceptions.RequestException as e:
            print(f"API Request Error: {e}")
            return "Sorry, I'm having trouble connecting to the sports database right now."
    # -----------------------------------------------------------------
    # ----------------------------------------

    def get_response(self, user_input):
        user_vector = self.vectorizer.transform([user_input])
        similarities = cosine_similarity(user_vector, self.tfidf_matrix)
        scores = similarities[0]
        max_score = max(scores)
        best_match_index = scores.tolist().index(max_score)

        if max_score >= self.confidence_threshold:
            best_tag = self.pattern_tags[best_match_index]

            # --- UPGRADED LOGIC WITH POS TAGGING ---
            if best_tag == 'player_info':
                # 1. Tokenize and tag the user's input sentence
                tokens = nltk.word_tokenize(user_input)
                tagged_words = nltk.pos_tag(tokens)
                
                # 2. Extract words that are tagged as Proper Nouns (NNP)
                player_name_parts = [word for word, tag in tagged_words if tag == 'NNP']
                
                # 3. Check if we actually found a name
                if player_name_parts:
                    player_name = " ".join(player_name_parts)
                    return self._fetch_player_info(player_name)
                else:
                    # Fallback if no proper noun was found
                    return "I'm not sure which player you're asking about. Can you be more specific?"

            else:
                # Standard response for other intents
                for intent in self.intents['intents']:
                    if intent['tag'] == best_tag:
                        return random.choice(intent['responses'])
        
        return "I don't understand that. Try asking about players or teams."
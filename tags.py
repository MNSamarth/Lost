import whisper
import spacy

def transcribe_and_extract_entities_with_whisper(audio_file_path):
    """
    Transcribes an audio file using Whisper and extracts specific entities like place, name, year, etc.

    Args:
        audio_file_path (str): Path to the audio file.

    Returns:
        dict: A dictionary containing the transcription and extracted entities.
    """
    try:
        # Load Whisper model (choose the model size: tiny, base, small, medium, large)
        model = whisper.load_model("small")

        # Transcribe the audio
        print("Transcribing audio...")
        result = model.transcribe(audio_file_path)
        transcription = result['text']

        # Load spaCy's English model for NER
        nlp = spacy.load("en_core_web_sm")

        # Process the transcription text
        doc = nlp(transcription)

        # Extract specific entities
        entities = {
            "Names": [],
            "Places": [],
            "Dates": [],
            "Other": []
        }

        for ent in doc.ents:
            if ent.label_ in ["PERSON"]:
                entities["Names"].append(ent.text)
            elif ent.label_ in ["GPE", "LOC"]:
                entities["Places"].append(ent.text)
            elif ent.label_ in ["DATE"]:
                entities["Dates"].append(ent.text)
            else:
                entities["Other"].append((ent.text, ent.label_))

        return {"transcription": transcription, "entities": entities}

    except Exception as e:
        print(f"An error occurred: {e}")
        return None

# Example usage
audio_file = r"C:\Users\win10\Desktop\Lost1\transcript3 [vocals].mp3"  # Replace with your audio file path
result = transcribe_and_extract_entities_with_whisper(audio_file)

if result:
    print("\nTranscription:")
    print(result["transcription"])
    print("\nExtracted Entities:")
    for entity_type, values in result["entities"].items():
        print(f"{entity_type}: {values}")

# import whisper
# import spacy
# from nltk.sentiment import SentimentIntensityAnalyzer
# from nltk.tokenize import word_tokenize
# from collections import Counter
# import csv
# import nltk

# # Ensure necessary NLTK data is downloaded
# nltk.download('punkt_tab')
# nltk.download('vader_lexicon')
# nltk.download('punkt')

# def transcribe_analyze_save(audio_file_path, output_csv):
#     """
#     Transcribes an audio file, performs entity extraction, sentiment analysis, and saves results to a CSV.

#     Args:
#         audio_file_path (str): Path to the audio file.
#         output_csv (str): Path to save the results as a CSV file.

#     Returns:
#         dict: A dictionary containing transcription, entities, sentiment, and unique keywords.
#     """
#     try:
#         # Load Whisper model
#         model = whisper.load_model("base")

#         # Transcribe the audio
#         print("Transcribing audio...")
#         result = model.transcribe(audio_file_path)
#         transcription = result['text']

#         # Load spaCy's English model for NER
#         nlp = spacy.load("en_core_web_sm")
#         doc = nlp(transcription)

#         # Extract specific entities
#         entities = {
#             "Names": [],
#             "Places": [],
#             "Dates": [],
#             "Other": []
#         }
#         for ent in doc.ents:
#             if ent.label_ in ["PERSON"]:
#                 entities["Names"].append(ent.text)
#             elif ent.label_ in ["GPE", "LOC"]:
#                 entities["Places"].append(ent.text)
#             elif ent.label_ in ["DATE"]:
#                 entities["Dates"].append(ent.text)
#             else:
#                 entities["Other"].append((ent.text, ent.label_))

#         # Perform sentiment analysis
#         sia = SentimentIntensityAnalyzer()
#         sentiment = sia.polarity_scores(transcription)

#         # Extract unique keywords
#         tokens = word_tokenize(transcription)
#         keywords = [word.lower() for word in tokens if word.isalnum()]
#         unique_keywords = Counter(keywords).most_common(10)

#         # Save results to CSV
#         with open(output_csv, mode='w', newline='', encoding='utf-8') as file:
#             writer = csv.writer(file)
#             writer.writerow(["Transcription", "Names", "Places", "Dates", "Other Entities", "Sentiment", "Keywords"])
#             writer.writerow([
#                 transcription,
#                 ", ".join(entities["Names"]),
#                 ", ".join(entities["Places"]),
#                 ", ".join(entities["Dates"]),
#                 ", ".join([f"{item[0]} ({item[1]})" for item in entities["Other"]]),
#                 sentiment,
#                 ", ".join([f"{word} ({count})" for word, count in unique_keywords])
#             ])

#         return {
#             "transcription": transcription,
#             "entities": entities,
#             "sentiment": sentiment,
#             "keywords": unique_keywords
#         }

#     except Exception as e:
#         print(f"An error occurred: {e}")
#         return None


# # Example usage
# audio_file = r"C:\Users\win10\Desktop\Lost1\transcript3 [vocals].mp3"  # Replace with your audio file path
# output_csv = r"C:\Users\win10\Downloads\transcription_analysis.csv"  # Replace with your desired output CSV path

# result = transcribe_analyze_save(audio_file, output_csv)

# if result:
#     print("\nTranscription:")
#     print(result["transcription"])
#     print("\nExtracted Entities:")
#     for entity_type, values in result["entities"].items():
#         print(f"{entity_type}: {values}")
#     print("\nSentiment Analysis:")
#     print(result["sentiment"])
#     print("\nUnique Keywords:")
#     print(result["keywords"])
#     print(f"\nResults saved to {output_csv}")

# import whisper
# import spacy
# from nltk.sentiment import SentimentIntensityAnalyzer
# import csv
# import nltk

# # Ensure necessary NLTK data is downloaded
# nltk.download('vader_lexicon')

# def transcribe_analyze_save(audio_file_path, output_csv):
#     """
#     Transcribes an audio file, performs entity extraction, sentiment analysis, and saves results to a CSV.

#     Args:
#         audio_file_path (str): Path to the audio file.
#         output_csv (str): Path to save the results as a CSV file.

#     Returns:
#         dict: A dictionary containing transcription, entities, and sentiment.
#     """
#     try:
#         # Load Whisper model
#         model = whisper.load_model("tiny")

#         # Transcribe the audio
#         print("Transcribing audio...")
#         result = model.transcribe(audio_file_path)
#         transcription = result['text']

#         # Load spaCy's English model for NER
#         nlp = spacy.load("en_core_web_sm")
#         doc = nlp(transcription)

#         # Extract specific entities
#         entities = {
#             "Names": [],
#             "Places": [],
#             "Dates": [],
#             "Other": []
#         }
#         for ent in doc.ents:
#             if ent.label_ in ["PERSON"]:
#                 entities["Names"].append(ent.text)
#             elif ent.label_ in ["GPE", "LOC"]:
#                 entities["Places"].append(ent.text)
#             elif ent.label_ in ["DATE"]:
#                 entities["Dates"].append(ent.text)
#             else:
#                 entities["Other"].append((ent.text, ent.label_))

#         # Perform sentiment analysis
#         sia = SentimentIntensityAnalyzer()
#         sentiment = sia.polarity_scores(transcription)

#         # Save results to CSV
#         with open(output_csv, mode='w', newline='', encoding='utf-8') as file:
#             writer = csv.writer(file)
#             writer.writerow(["Transcription", "Names", "Places", "Dates", "Other Entities", "Sentiment"])
#             writer.writerow([
#                 transcription,
#                 ", ".join(entities["Names"]),
#                 ", ".join(entities["Places"]),
#                 ", ".join(entities["Dates"]),
#                 ", ".join([f"{item[0]} ({item[1]})" for item in entities["Other"]]),
#                 sentiment
#             ])

#         return {
#             "transcription": transcription,
#             "entities": entities,
#             "sentiment": sentiment
#         }

#     except Exception as e:
#         print(f"An error occurred: {e}")
#         return None


# # Example usage
# audio_file = r"C:\Users\win10\Desktop\Lost1\transcript3 [vocals].mp3"  # Replace with your audio file path
# output_csv = r"C:\Users\win10\Desktop\Lost1\transcription_analysis.csv"  # Replace with your desired output CSV path

# result = transcribe_analyze_save(audio_file, output_csv)

# if result:
#     print("\nTranscription:")
#     print(result["transcription"])
#     print("\nExtracted Entities:")
#     for entity_type, values in result["entities"].items():
#         print(f"{entity_type}: {values}")
#     print("\nSentiment Analysis:")
#     print(result["sentiment"])
#     print(f"\nResults saved to {output_csv}")

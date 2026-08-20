# # import os
# # import csv
# # import whisper
# # import nltk
# # from pydub import AudioSegment

# # # Download necessary NLTK resources.
# # nltk.download('punkt')
# # nltk.download('averaged_perceptron_tagger')
# # nltk.download('maxent_ne_chunker')
# # nltk.download('maxent_ne_chunker_tab')
# # nltk.download('words')

# # def convert_to_wav(input_path, target_format="wav"):
# #     """
# #     Convert an audio file to WAV format.
# #     Returns the path to the converted file.
# #     """
# #     audio = AudioSegment.from_file(input_path)
# #     output_path = os.path.splitext(input_path)[0] + f".{target_format}"
# #     audio.export(output_path, format=target_format)
# #     return output_path

# # def load_transcription_model(model_size="base"):
# #     """
# #     Load the Whisper model.
# #     Smaller models (e.g., "base") are faster but may be less accurate.
# #     """
# #     model = whisper.load_model(model_size)
# #     return model

# # def transcribe_audio(model, audio_path, forced_language=None):
# #     """
# #     Transcribe audio using the Whisper model.
    
# #     Args:
# #         model: The loaded Whisper model.
# #         audio_path: Path to the WAV audio file.
# #         forced_language: If specified, forces transcription in that language.
        
# #     Returns:
# #         A tuple (transcription, detected_language) where:
# #           - transcription: the transcription text.
# #           - detected_language: the language code detected by Whisper.
# #     """
# #     # If you want to force a language, pass the language code;
# #     # otherwise, let Whisper detect the language automatically.
# #     if forced_language:
# #         result = model.transcribe(audio_path, language=forced_language)
# #     else:
# #         result = model.transcribe(audio_path)
# #     transcription = result.get("text", "")
# #     detected_language = result.get("language", "und")  # "und" for undefined
# #     return transcription, detected_language

# # def extract_entities_nltk(text):
# #     """
# #     Extract named entities from English text using NLTK.
    
# #     This function tokenizes the text, performs POS tagging, and then
# #     uses nltk.ne_chunk to identify named entities. It groups the entities
# #     into four categories: Names, Places, Dates, and Other.
    
# #     Note: NLTK's NER works best for English.
# #     """
# #     # Tokenize the text.
# #     tokens = nltk.word_tokenize(text)
# #     # Get part-of-speech tags.
# #     pos_tags = nltk.pos_tag(tokens)
# #     # Generate a named entity tree.
# #     tree = nltk.ne_chunk(pos_tags, binary=False)
    
# #     entities = {
# #         "Names": [],
# #         "Places": [],
# #         "Dates": [],
# #         "Other": []
# #     }
    
# #     # Traverse the tree to extract entities.
# #     for subtree in tree:
# #         if hasattr(subtree, 'label'):
# #             label = subtree.label()
# #             # Join tokens that form the named entity.
# #             entity_name = " ".join(token for token, pos in subtree.leaves())
# #             if label == "PERSON":
# #                 entities["Names"].append(entity_name)
# #             elif label in ["GPE", "LOCATION"]:
# #                 entities["Places"].append(entity_name)
# #             elif label == "DATE":
# #                 entities["Dates"].append(entity_name)
# #             else:
# #                 entities["Other"].append(entity_name)
    
# #     # Remove duplicate entries.
# #     for key in entities:
# #         entities[key] = list(set(entities[key]))
    
# #     return entities

# # def store_details_to_csv(file_name, transcription, detected_language, entities, recommended="No", csv_file="output.csv"):
# #     """
# #     Store the file details (transcription, detected language, extracted entities, and recommendation flag)
# #     into a CSV file. Only unique file entries (based on the file name) are added.
# #     """
# #     # Check if the file entry already exists.
# #     unique = True
# #     if os.path.exists(csv_file):
# #         with open(csv_file, "r", newline="", encoding="utf-8") as f:
# #             reader = csv.DictReader(f)
# #             for row in reader:
# #                 if row["File Name"] == file_name:
# #                     unique = False
# #                     break
    
# #     if unique:
# #         file_exists = os.path.exists(csv_file)
# #         with open(csv_file, "a", newline="", encoding="utf-8") as f:
# #             fieldnames = ["File Name", "Detected Language", "Transcription", "Names", "Places", "Dates", "Other", "Most Recommended"]
# #             writer = csv.DictWriter(f, fieldnames=fieldnames)
# #             # If the file doesn't exist, write header.
# #             if not file_exists:
# #                 writer.writeheader()
# #             writer.writerow({
# #                 "File Name": file_name,
# #                 "Detected Language": detected_language,
# #                 "Transcription": transcription,
# #                 "Names": ";".join(entities.get("Names", [])) if entities else "",
# #                 "Places": ";".join(entities.get("Places", [])) if entities else "",
# #                 "Dates": ";".join(entities.get("Dates", [])) if entities else "",
# #                 "Other": ";".join(entities.get("Other", [])) if entities else "",
# #                 "Most Recommended": recommended
# #             })
# #         print(f"Data for '{file_name}' stored in '{csv_file}'.")
# #     else:
# #         print(f"Data for '{file_name}' already exists in '{csv_file}'.")

# # def main(audio_file_path, whisper_model_size="base", forced_language=None, recommended="No"):
# #     # Convert the audio file to WAV if needed.
# #     if not audio_file_path.lower().endswith(".wav"):
# #         print(f"Converting '{audio_file_path}' to WAV format...")
# #         audio_path = convert_to_wav(audio_file_path, target_format="wav")
# #     else:
# #         audio_path = audio_file_path
    
# #     # Load the Whisper transcription model.
# #     print(f"Loading Whisper model '{whisper_model_size}'...")
# #     model = load_transcription_model(whisper_model_size)
    
# #     # Transcribe the audio and detect the language.
# #     print("Transcribing audio...")
# #     transcription, detected_language = transcribe_audio(model, audio_path, forced_language)
# #     print("\n--- Transcription ---")
# #     print(transcription)
# #     print(f"Detected Language: {detected_language}")
    
# #     # Based on the detected language, decide whether to use NLTK.
# #     if detected_language == "en":
# #         print("\nExtracting entities using NLTK...")
# #         entities = extract_entities_nltk(transcription)
# #     else:
# #         print(f"\nNo dedicated entity extractor available for language '{detected_language}'.")
# #         entities = None  # Or you could call another extractor if available.
    
# #     if entities:
# #         print("\n--- Extracted Entities ---")
# #         for category, items in entities.items():
# #             print(f"{category}: {items}")
    
# #     # Store the results in the CSV file.
# #     store_details_to_csv(os.path.basename(audio_file_path), transcription, detected_language, entities, recommended=recommended)

# # if __name__ == "__main__":
# #     # Replace 'your_audio_file.mp3' with the path to your audio file.
# #     input_audio = "transcript3 [vocals].mp3"
# #     # Call main without forcing a language so that Whisper auto-detects it.
# #     main(input_audio, whisper_model_size="base", forced_language=None, recommended="No")


import os
import csv
import whisper
import nltk
from pydub import AudioSegment

# Download necessary NLTK resources (used only for English extraction).
nltk.download('punkt')
nltk.download('averaged_perceptron_tagger')
nltk.download('maxent_ne_chunker')
nltk.download('maxent_ne_chunker_tab')
nltk.download('words')

def convert_to_wav(input_path, target_format="wav"):
    """
    Convert an audio file to WAV format.
    Returns the path to the converted file.
    """
    audio = AudioSegment.from_file(input_path)
    output_path = os.path.splitext(input_path)[0] + f".{target_format}"
    audio.export(output_path, format=target_format)
    return output_path

def load_transcription_model(model_size="base"):
    """
    Load the Whisper model.
    Smaller models (e.g., "base") are faster but may be less accurate.
    """
    model = whisper.load_model(model_size)
    return model

def transcribe_audio(model, audio_path, forced_language=None):
    """
    Transcribe audio using the Whisper model.
    
    Args:
        model: The loaded Whisper model.
        audio_path: Path to the WAV audio file.
        forced_language: If specified, forces transcription in that language.
        
    Returns:
        A tuple (transcription, detected_language) where:
          - transcription: the transcription text.
          - detected_language: the language code (if forced, this will match the forced code).
    """
    if forced_language:
        result = model.transcribe(audio_path, language=forced_language)
    else:
        result = model.transcribe(audio_path)
    transcription = result.get("text", "")
    detected_language = result.get("language", "und")  # "und" for undefined
    return transcription, detected_language

def extract_entities_nltk(text):
    """
    Extract named entities from English text using NLTK.
    
    This function tokenizes the text, performs POS tagging, and then
    uses nltk.ne_chunk to identify named entities. It groups the entities
    into four categories: Names, Places, Dates, and Other.
    
    Note: NLTK's NER works best for English.
    """
    tokens = nltk.word_tokenize(text)
    pos_tags = nltk.pos_tag(tokens)
    tree = nltk.ne_chunk(pos_tags, binary=False)
    
    entities = {
        "Names": [],
        "Places": [],
        "Dates": [],
        "Other": []
    }
    
    for subtree in tree:
        if hasattr(subtree, 'label'):
            label = subtree.label()
            entity_name = " ".join(token for token, pos in subtree.leaves())
            if label == "PERSON":
                entities["Names"].append(entity_name)
            elif label in ["GPE", "LOCATION"]:
                entities["Places"].append(entity_name)
            elif label == "DATE":
                entities["Dates"].append(entity_name)
            else:
                entities["Other"].append(entity_name)
    
    # Remove duplicates.
    for key in entities:
        entities[key] = list(set(entities[key]))
    
    return entities

def store_details_to_csv(file_name, transcription, detected_language, entities, recommended="No", csv_file="output.csv"):
    """
    Store the file details (transcription, detected language, extracted entities, and recommendation flag)
    into a CSV file. Only unique file entries (based on the file name) are added.
    """
    unique = True
    if os.path.exists(csv_file):
        with open(csv_file, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row["File Name"] == file_name:
                    unique = False
                    break
    
    if unique:
        file_exists = os.path.exists(csv_file)
        with open(csv_file, "a", newline="", encoding="utf-8") as f:
            fieldnames = ["File Name", "Detected Language", "Transcription", "Names", "Places", "Dates", "Other", "Most Recommended"]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            if not file_exists:
                writer.writeheader()
            writer.writerow({
                "File Name": file_name,
                "Detected Language": detected_language,
                "Transcription": transcription,
                "Names": ";".join(entities.get("Names", [])) if entities else "",
                "Places": ";".join(entities.get("Places", [])) if entities else "",
                "Dates": ";".join(entities.get("Dates", [])) if entities else "",
                "Other": ";".join(entities.get("Other", [])) if entities else "",
                "Most Recommended": recommended
            })
        print(f"Data for '{file_name}' stored in '{csv_file}'.")
    else:
        print(f"Data for '{file_name}' already exists in '{csv_file}'.")

def check_for_recommendations(entities, file_name, csv_file="output.csv"):
    """
    Check the CSV file for existing entries and return a recommendation if a match is found
    based on extracted entities (Names, Places, Dates, Others).
    """
    recommended_title = None

    if os.path.exists(csv_file):
        with open(csv_file, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                # Check for matches in the entities
                for category in ["Names", "Places", "Dates", "Other"]:
                    for entity in entities.get(category, []):
                        if entity in row[category]:  # Check if the entity matches any in the row
                            recommended_title = row["File Name"]
                            break
                if recommended_title:
                    break

    return recommended_title if recommended_title else "No"

def main(audio_file_path, whisper_model_size=None, forced_language=None):
    # Convert to WAV if needed.
    if not audio_file_path.lower().endswith(".wav"):
        print(f"Converting '{audio_file_path}' to WAV format...")
        audio_path = convert_to_wav(audio_file_path, target_format="wav")
    else:
        audio_path = audio_file_path
    
    # Load the Whisper transcription model based on the detected language.
    print("Loading Whisper model...")
    if forced_language == "en":
        model = load_transcription_model("tiny")  # Use tiny model for English
    else:
        model = load_transcription_model("base")  # Use base model for other languages

    print("Transcribing audio...")
    transcription, detected_language = transcribe_audio(model, audio_path, forced_language)
    print("\n--- Transcription ---")
    print(transcription)
    print(f"Detected Language: {detected_language}")

    # For English, use NLTK entity extraction.
    if detected_language == "en":
        print("\nExtracting entities using NLTK...")
        entities = extract_entities_nltk(transcription)
        print("\n--- Extracted Entities ---")
        for category, items in entities.items():
            print(f"{category}: {items}")
    else:
        print(f"\nNo dedicated entity extractor available for language '{detected_language}'.")
        entities = None  # Or set entities to an empty dictionary.

    # Check for recommendations based on the output CSV file.
    recommended = check_for_recommendations(entities, os.path.basename(audio_file_path))

    store_details_to_csv(os.path.basename(audio_file_path), transcription, detected_language, entities, recommended=recommended)

if __name__ == "__main__":
    # Replace with your actual audio file.
    input_audio = "Power_English_Update.mp3"
    main(input_audio, whisper_model_size=None, forced_language=None)
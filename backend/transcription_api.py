# from flask import Flask, request, jsonify
# from flask_cors import CORS
# from pydub import AudioSegment
# import os
# import traceback
# import whisper

# app = Flask(__name__)
# CORS(app)  # This will enable CORS for all routes

# # Load the Whisper model once at startup
# print("Loading Whisper model...")
# model = whisper.load_model("base")
# print("Whisper model loaded successfully.")

# def convert_to_wav(input_path):
#     """Convert an audio file to WAV format if needed."""
#     file_name, file_extension = os.path.splitext(input_path)
#     output_path = f"{file_name}.wav"
    
#     if file_extension.lower() == '.mp3':
#         audio = AudioSegment.from_mp3(input_path)
#         audio.export(output_path, format="wav")
#         return output_path
#     return input_path  # Already WAV or other format

# def transcribe(audio_path, forced_language=None):
#     """Transcribe audio using the Whisper model."""
#     try:
#         if forced_language:
#             result = model.transcribe(audio_path, language=forced_language)
#         else:
#             result = model.transcribe(audio_path)
        
#         transcription = result.get("text", "")
#         detected_language = result.get("language", "und")  # "und" for undefined
        
#         return {
#             "transcription": transcription,
#             "language": detected_language,
#         }
#     except Exception as e:
#         print(f"Transcription error: {str(e)}")
#         traceback.print_exc()
#         raise

# @app.route('/transcribe', methods=['POST'])
# def handle_transcribe():
#     print("Transcription request received")
#     if 'file' not in request.files:
#         print("No file part in the request")
#         return jsonify({'error': 'No file part'}), 400
    
#     file = request.files['file']
#     if file.filename == '':
#         print("No selected file")
#         return jsonify({'error': 'No selected file'}), 400
    
#     try:
#         # Save the file temporarily
#         temp_dir = 'temp'
#         os.makedirs(temp_dir, exist_ok=True)
#         original_file_path = os.path.join(temp_dir, file.filename)
#         file.save(original_file_path)
#         print(f"File saved temporarily at: {original_file_path}")
        
#         # Convert to WAV if needed
#         wav_file_path = convert_to_wav(original_file_path)
#         print(f"Using audio file: {wav_file_path}")
        
#         # Perform transcription
#         result = transcribe(wav_file_path)
#         print(f"Transcription completed. Language: {result['language']}")
#         print(f"First 100 chars: {result['transcription'][:100]}...")
        
#         return jsonify(result)  # Return transcription and language
    
#     except Exception as e:
#         print(f"Error during processing: {str(e)}")
#         traceback.print_exc()
#         return jsonify({'error': str(e)}), 500

# if __name__ == '__main__':
#     print("Starting Flask server for transcription")
#     app.run(port=5001, debug=True)

from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import whisper
import nltk
from pydub import AudioSegment
import traceback

# Download necessary NLTK resources (used only for English extraction)
nltk.download('punkt', quiet=True)
nltk.download('averaged_perceptron_tagger', quiet=True)
nltk.download('maxent_ne_chunker', quiet=True)
nltk.download('maxent_ne_chunker_tab', quiet=True)
nltk.download('words', quiet=True)

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Load the Whisper model once at startup
print("Loading Whisper model...")
model = whisper.load_model("base")
print("Whisper model loaded successfully.")

def convert_to_wav(input_path):
    """Convert an audio file to WAV format if needed."""
    file_name, file_extension = os.path.splitext(input_path)
    output_path = f"{file_name}.wav"
    
    if file_extension.lower() == '.mp3':
        audio = AudioSegment.from_mp3(input_path)
        audio.export(output_path, format="wav")
        return output_path
    return input_path  # Already WAV or other format

def transcribe(audio_path, forced_language=None):
    """Transcribe audio using the Whisper model."""
    try:
        if forced_language:
            result = model.transcribe(audio_path, language=forced_language)
        else:
            result = model.transcribe(audio_path)
        
        transcription = result.get("text", "")
        detected_language = result.get("language", "und")  # "und" for undefined
        
        # Extract entities if English
        entities = None
        if detected_language == "en":
            entities = extract_entities_nltk(transcription)
        
        return {
            "transcription": transcription,
            "language": detected_language,
            "entities": entities
        }
    except Exception as e:
        print(f"Transcription error: {str(e)}")
        traceback.print_exc()
        raise

def extract_entities_nltk(text):
    """Extract named entities from English text using NLTK."""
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
    
    # Remove duplicates
    for key in entities:
        entities[key] = list(set(entities[key]))
    
    return entities

@app.route('/transcribe', methods=['POST'])
def handle_transcribe():
    print("Transcription request received")
    if 'file' not in request.files:
        print("No file part in the request")
        return jsonify({'error': 'No file part'}), 400
    
    file = request.files['file']
    if file.filename == '':
        print("No selected file")
        return jsonify({'error': 'No selected file'}), 400
    
    # Get language parameter if provided
    language = request.form.get('language', None)
    
    try:
        # Save the file temporarily
        temp_dir = 'temp'
        os.makedirs(temp_dir, exist_ok=True)
        original_file_path = os.path.join(temp_dir, file.filename)
        file.save(original_file_path)
        print(f"File saved temporarily at: {original_file_path}")
        
        # Convert to WAV if needed
        wav_file_path = convert_to_wav(original_file_path)
        print(f"Using audio file: {wav_file_path}")

        
        # Perform transcription
        result = transcribe(wav_file_path, forced_language=language)
        print(f"Transcription completed. Language: {result['language']}")
        print(f"First 100 chars: {result['transcription'][:100]}...")
        # tags = extract_entities_nltk(result['transcription'])
        # result['tags']=tags
        
        return jsonify(result)
    
    except Exception as e:
        print(f"Error during processing: {str(e)}")
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500
    
    finally:
        # Clean up temporary files
        try:
            if 'original_file_path' in locals() and os.path.exists(original_file_path):
                os.remove(original_file_path)
                print(f"Removed temporary file: {original_file_path}")
            
            if 'wav_file_path' in locals() and os.path.exists(wav_file_path) and wav_file_path != original_file_path:
                os.remove(wav_file_path)
                print(f"Removed temporary WAV file: {wav_file_path}")
        except Exception as e:
            print(f"Error during cleanup: {str(e)}")

if __name__ == '__main__':
    print("Starting Flask server for transcription on port 5001")
    app.run(port=5001, debug=True)
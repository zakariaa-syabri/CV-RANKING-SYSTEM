import re

def rejoin_split_words(text):
    """
    Rejoins words that have been split across lines (e.g., 'intelli-\ngibility' to 'intelligibility').
    """
    # Regex pattern to match a line ending with a hyphen followed by the continuation of the word
    # This will capture a word split across two lines
    split_word_pattern = re.compile(r'(\S+)-\s*\n\s*(\S+)')

    # Process text to join split words
    # This regex will find any word ending with a hyphen and continue it onto the next line
    text = re.sub(split_word_pattern, r'\1\2', text)

    return text

# Example usage
text_with_split_words = """
Transcription and translation of Darija (Moroccan Arabic).
• Audio Transcription Model:Utilizes the Wav2Vec2-large-XLSR-53 model, a state-of-
the-art model for speech recognition, fine-tuned on a Darija Dataset, to transcribe
audio into accurate text.
• Translation Model: Leverages a fine-tuned version of Helsinki-NLP/opus-mt-ar-en,
trained on the None dataset, to translate the transcriptions from Darija into En-
github.com/AnassBe34/darijavoicetranslat
glish.
Voice anonymization
• developed a model that anonymizes audio while preserving intelligibility and nat-
uralness.
github.com/include07/VPC25M400.git2
Predicting the Potential Growth of Football Players
• This is a side project that utilize machine learning models, such as Logistic Regres-
sion, Random Forest, and XGBoost, to analyze player data and predict potential.
"""

cleaned_text = rejoin_split_words(text_with_split_words)
print(cleaned_text)

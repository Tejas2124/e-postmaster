import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
import string
import nltk
from nltk.tokenize import word_tokenize
from nltk.stem.porter import PorterStemmer
nltk.download('punkt')
nltk.download('punkt_tab')

exclude = string.punctuation
ps = PorterStemmer()

def remove_punc(text):
    return text.translate(str.maketrans('', '', exclude))


def stem_words(text):
    if isinstance(text, list):
        text = " ".join(text)
    return " ".join([ps.stem(word) for word in text.split()])

def preprocess(text):
    text = text.lower()
    text = remove_punc(text)
    stemmed = stem_words(text)
    return stemmed.split()
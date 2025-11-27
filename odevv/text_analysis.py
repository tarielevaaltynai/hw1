
text = """
DAME Agatha MARY Clarissa Christie, was an English author known for her 66 detective novels and 14 short story collections, particularly those revolving around fictional detectives Hercule Poirot and Miss Marple. She is widely regarded as one of the greatest writers, particularly in the mystery genre.[1][2]
"""


import re
import string
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk import ngrams
from collections import Counter


nltk.download('stopwords')
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('wordnet')
nltk.download('omw-1.4')


def clean_text(t):
    t = t.lower()  
    t = re.sub(r"\d+", "", t)  
    for p in string.punctuation: 
        t = t.replace(p, "")
    t = " ".join(t.split()) 
    return t


cleaned_text = clean_text(text)
print("Temizlenmiş metin:")
print(cleaned_text)
print()



tokens = cleaned_text.split()
print("Tokenlar:")
print(tokens)
print()


stops = stopwords.words('english')
filtered_tokens = [word for word in tokens if word not in stops]
print("Stop-word'ler kaldırdıktan sonra:")
print(filtered_tokens)
print()

stemmer = PorterStemmer()
stemmed_tokens = [stemmer.stem(word) for word in filtered_tokens]
print("Stemming'ten sonra:")
print(stemmed_tokens)
print()


lemmatizer = WordNetLemmatizer()
lemmatized_tokens = [lemmatizer.lemmatize(word) for word in filtered_tokens]
print("Lemmatization'den sonra:")
print(lemmatized_tokens)
print()


words_for_ngrams = lemmatized_tokens


bigrams = list(ngrams(words_for_ngrams, 2))
bigram_counts = Counter(bigrams)
print("BIGRAMS:")
for bigram, count in bigram_counts.most_common():
    print(f"{bigram}: {count}")
print()


trigrams = list(ngrams(words_for_ngrams, 3))
trigram_counts = Counter(trigrams)
print("TRIGRAMS:")
for trigram, count in trigram_counts.most_common():
    print(f"{trigram}: {count}")
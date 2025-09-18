# -------------------------------------------------------------------------
# AUTHOR: Jason Mar
# FILENAME: similarity.py
# SPECIFICATION: Computing cosine similarity between documents
# FOR: CS 4440 (Data Mining) - Assignment #1
# TIME SPENT: 3 hours
# -----------------------------------------------------------*/

# IMPORTANT NOTE: DO NOT USE ANY ADVANCED PYTHON LIBRARY TO COMPLETE THIS CODE SUCH AS numpy or pandas.
# You have to work here only with standard dictionaries, lists, and arrays


# NOTE:    THIS FILE TAKES ABOUT 1 MINUTE TO RUN ON MY MACHINE, PLEASE BE PATIENT

import csv
from sklearn.metrics.pairwise import cosine_similarity
import collections

documents = []

# Reading the documents in a csv file
with open("cleaned_documents.csv", "r") as csvfile:
    reader = csv.reader(csvfile)
    for i, row in enumerate(reader):
        if i > 0:  # skipping the header
            documents.append(row)

#Building the document-term matrix by using binary encoding.
#You must identify each distinct word in the collection using the white space as
#your character delimiter.
#--> add your Python code here

# Structure: docTermMatrix[0][doc_id] = {'word': 1 or 0} aka. is the word there or not
docTermMatrix = [{}]

"""
the idea here is to create dictionaries that describe 
each document. that way we can later deconstruct the dictionaries
to create arrays.
"""
for document in documents:
    doc_id = document[0]  # first column is document ID
    words = document[1].split()
    word_presence = {}
    for word in words:
        word_presence[word] = 1  # mark presence because of binary encoding
    docTermMatrix[0][doc_id] = word_presence



# Compare the pairwise cosine similarities and store the highest one
# Use cosine_similarity([X], [Y]) to calculate the similarities between 2 vectors
# --> Add your Python code here
def compare_docs(set1, set2):

    # create union of 2 sets of keys to ensure we get all keys 
    # and fill in the 0s for both docs
    all_keys = set(set1.keys()) | set(set2.keys())

    # create 2 arrays for each dictionary that describes a document
    x, y = [], []
    for key in all_keys:
        x.append(set1.get(key, 0))
        y.append(set2.get(key, 0))
    return cosine_similarity([x], [y])[0][0]


# Print the highest cosine similarity following the information below
# The most similar documents are document 10 and document 100 with cosine similarity = x
# --> Add your Python code here

maxSim = float('-inf')
doc1, doc2 = None, None

# list of all keys/documents, to help iterate through all docs
keys = list(docTermMatrix[0].keys())

for i in range(len(keys)):
    for j in range(i + 1, len(keys)):
        sim = compare_docs(docTermMatrix[0][keys[i]], docTermMatrix[0][keys[j]])
        if sim > maxSim:
            maxSim = sim
            doc1, doc2 = keys[i], keys[j]

print(f"The most similar documents are document {doc1} and document {doc2} with cosine similarity = {maxSim}")

# NOTE:    THIS FILE TAKES ABOUT 1 MINUTE TO RUN ON MY MACHINE, PLEASE BE PATIENT

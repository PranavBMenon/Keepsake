from keybert import KeyBERT
text = "The image shows an orange tabby cat sitting on the edge of the Eiffel Tower in Paris, France. The cat is wearing a black jacket with a blue leash attached to it. The jacket has a hood and appears to be made of a soft fabric. The background shows the city skyline with buildings and trees. The sky is overcast and the overall mood of the image is peaceful and serene"
kw_model = KeyBERT()
keywords = kw_model.extract_keywords(text,keyphrase_ngram_range=(1,1),stop_words='english',top_n=15, use_mmr=True,diversity=0.7)
print(keywords)
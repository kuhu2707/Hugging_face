#Task 1: Search for a sentiment analysis model on Hugging Face and use it on sample text

from transformers import pipeline 

generator = pipeline("sentiment-analysis" , model="distilbert-base-uncased-finetuned-sst-2-english")

res = generator("i m feeling good working on hugging face")
print(res)




#---------------using tokenizer---------------------
from transformers import AutoTokenizer , AutoModelForSequenceClassification

import utils.transport
import utils.session
generator = pipeline("sentiment-analysis")

model_name = "distilbert-base-uncased-finetuned-sst-2-english" 
model=AutoModelForSequenceClassification.from_pretrained(model_name)
tokenizer = AutoTokenizer.from_pretrained(model_name)

res = generator("i m in very difficult sictuatin and feeling very low!")
print(res)
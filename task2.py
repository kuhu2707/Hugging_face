#Task 2: Use a pre-trained TTS model (like from espnet or Hugging Face) to generate voice from text.
#working in jupyter notebook
from transformers import pipeline        
from IPython.display import Audio


pipe = pipeline("text-to-speech" , model="suno/bark-small")

text = "Hello, welcome to the world of AI"

output = pipe(text)

output 

Audio(output['audio'] , rate=output['sampling_rate'])


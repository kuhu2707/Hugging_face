# TASK6: Load a Hugging Face dataset (e.g., imdb) and print 10 samples.

from datasets import load_dataset

# Loading IMDB dataset 
dataset = load_dataset("imdb", split="train")


for i in range(10):
    print(f"--- Sample {i+1} ---")
    print("Text:", dataset[i]["text"])
    print("Label:", dataset[i]["label"])  # 0 = negative, 1 = positive
    print()
    
    
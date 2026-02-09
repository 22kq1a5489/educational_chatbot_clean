from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import torch

MODEL_PATH = "./flan_t5_educational_model"

tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_PATH)

def generate_questions(text):
    prompt = f"""
Generate 5 important academic questions from the following content:

{text}
"""
    inputs = tokenizer(prompt, return_tensors="pt", truncation=True, max_length=512)
    outputs = model.generate(inputs["input_ids"], max_new_tokens=200)

    questions = tokenizer.decode(outputs[0], skip_special_tokens=True)
    return questions


def generate_answer(question, context):
    prompt = f"""
Answer the following question based only on the given content.

Content:
{context}

Question:
{question}
"""
    inputs = tokenizer(prompt, return_tensors="pt", truncation=True, max_length=512)
    outputs = model.generate(inputs["input_ids"], max_new_tokens=200)

    return tokenizer.decode(outputs[0], skip_special_tokens=True)
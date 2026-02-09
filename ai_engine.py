from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import torch
import os

MODEL_PATH = r"C:\Users\vyshn\Downloads\education\flan_t5_educational_model\flan_t5_educational_model"

class AIEngine:
    def __init__(self):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        print(f"Device set to use {self.device}")

        if not os.path.exists(MODEL_PATH):
            raise FileNotFoundError(f"Model path not found: {MODEL_PATH}")

        self.tokenizer = AutoTokenizer.from_pretrained(
            MODEL_PATH,
            use_fast=False   # 🔥 CRITICAL FOR WINDOWS + T5
        )

        self.model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_PATH)
        self.model.to(self.device)

    def get_response(self, user_message):
        prompt = (
            "You are an educational assistant. "
            "Explain the concept clearly and simply.\n\n"
            f"Question: {user_message}\nAnswer:"
        )

        inputs = self.tokenizer(
            prompt,
            return_tensors="pt",
            truncation=True,
            max_length=512
        ).to(self.device)

        outputs = self.model.generate(
            inputs["input_ids"],
            max_new_tokens=200,
            do_sample=True,
            temperature=0.6,
            top_p=0.9,
            repetition_penalty=1.3,
            no_repeat_ngram_size=3
        )

        return self.tokenizer.decode(outputs[0], skip_special_tokens=True)

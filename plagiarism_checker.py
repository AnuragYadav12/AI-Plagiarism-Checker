import os
import re
import threading
import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter import ttk
from docx import Document

import pandas as pd
import matplotlib.pyplot as plt

from PyPDF2 import PdfReader
from docx import Document

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import getSampleStyleSheet

import ttkbootstrap as tb

print("Loading AI Model...")

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

print("Model Loaded Successfully")


def read_pdf(file_path):

    text = ""

    reader = PdfReader(file_path)

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


def read_docx(file_path):

    doc = Document(file_path)

    text = "\n".join(
        [p.text for p in doc.paragraphs]
    )

    return text


def read_txt(file_path):

    with open(
        file_path,
        "r",
        encoding="utf-8",
        errors="ignore"
    ) as file:

        return file.read()


def load_document(file_path):

    extension = os.path.splitext(
        file_path
    )[1].lower()

    if extension == ".pdf":
        return read_pdf(file_path)

    elif extension == ".docx":
        return read_docx(file_path)

    else:
        return read_txt(file_path)
    
def extract_sentences(text):

    sentences = re.split(
    r'[.!?\n]+',
    text
)

    sentences = [
        s.strip()
        for s in sentences
        if len(s.strip()) > 10
    ]

    return sentences

def semantic_similarity(
        text1,
        text2
):

    embeddings = model.encode(
        [text1, text2]
    )

    score = cosine_similarity(
        [embeddings[0]],
        [embeddings[1]]
    )[0][0]

    return score * 100

def sentence_matching(
        sentences1,
        sentences2,
        threshold=0.70
):

    matches = []

    emb1 = model.encode(sentences1)
    emb2 = model.encode(sentences2)

    for i, e1 in enumerate(emb1):

        similarities = cosine_similarity(
            [e1],
            emb2
        )[0]

        best_idx = similarities.argmax()

        best_score = similarities[best_idx]

        if best_score >= threshold:

            matches.append(
                (
                    sentences1[i],
                    sentences2[best_idx],
                    round(best_score * 100, 2)
                )
            )

    matches = sorted(
        matches,
        key=lambda x: x[2],
        reverse=True
    )

    return matches[:20]


class PlagiarismChecker:

    def __init__(self, root):

        self.root = root

        self.doc1_text = ""
        self.doc2_text = ""

        self.matches = []

        self.build_ui()

    def build_ui(self):

        self.root.title(
            "AI Plagiarism Checker"
        )

        self.root.geometry(
            "1600x900"
        )

        main_frame = tb.Frame(
            self.root
        )

        main_frame.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        left_frame = tb.LabelFrame(
            main_frame,
            text="Document 1"
        )

        left_frame.pack(
            side="left",
            fill="both",
            expand=True,
            padx=5
        )

        right_frame = tb.LabelFrame(
            main_frame,
            text="Document 2"
        )

        right_frame.pack(
            side="left",
            fill="both",
            expand=True,
            padx=5
        )

        self.text1 = tk.Text(
            left_frame,
            wrap="word"
        )

        self.text1.pack(
            fill="both",
            expand=True
        )

        self.text2 = tk.Text(
            right_frame,
            wrap="word"
        )

        self.text2.pack(
            fill="both",
            expand=True
        )

        btn_frame = tb.Frame(
            self.root
        )

        btn_frame.pack(
            pady=10
        )

        tb.Button(
            btn_frame,
            text="Load File 1",
            command=self.load_file1,
            bootstyle="success"
        ).pack(
            side="left",
            padx=10
        )

        tb.Button(
            btn_frame,
            text="Load File 2",
            command=self.load_file2,
            bootstyle="info"
        ).pack(
            side="left",
            padx=10
        )

        tb.Button(
            btn_frame,
            text="Analyze",
            command=self.run_analysis,
            bootstyle="danger"
        ).pack(
            side="left",
            padx=10
        )
        self.progress = tb.Progressbar(
            self.root,
            length=800
        )

        self.progress.pack(
            pady=10
        )

        self.result_label = tb.Label(
            self.root,
            text="Similarity: 0%"
        )

        self.result_label.pack()

        self.risk_label = tb.Label(
            self.root,
            text="Risk Level: Unknown"
        )

        self.risk_label.pack()

        self.stats_label = tb.Label(
            self.root,
            text=""
        )

        self.stats_label.pack(
            pady=10
        )

        match_frame = tb.LabelFrame(
            self.root,
            text="Matched Sentences"
        )

        match_frame.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        self.match_box = tk.Text(
            match_frame,
            height=12
        )

        self.match_box.pack(
            fill="both",
            expand=True
        )
    def load_file1(self):

        file_path = filedialog.askopenfilename()

        if not file_path:
            return

        self.doc1_text = load_document(
            file_path
        )

        self.text1.delete(
            "1.0",
            tk.END
        )

        self.text1.insert(
            tk.END,
            self.doc1_text
        )


    def load_file2(self):

        file_path = filedialog.askopenfilename()

        if not file_path:
            return

        self.doc2_text = load_document(
            file_path
        )

        self.text2.delete(
            "1.0",
            tk.END
        )

        self.text2.insert(
            tk.END,
            self.doc2_text
        )

    def run_analysis(self):

        self.doc1_text = self.text1.get(
            "1.0",
            tk.END
        )

        self.doc2_text = self.text2.get(
            "1.0",
            tk.END
        )

        if not self.doc1_text.strip() or not self.doc2_text.strip():

            messagebox.showerror(
                "Error",
                "Please load both documents."
            )

            return

        similarity = semantic_similarity(
            self.doc1_text,
            self.doc2_text
        )

        self.progress["value"] = similarity

        self.result_label.config(
            text=f"Similarity: {similarity:.2f}%"
        )

        if similarity < 30:

            risk = "LOW"

        elif similarity < 70:

            risk = "MEDIUM"

        else:

            risk = "HIGH"

        self.risk_label.config(
            text=f"Risk Level: {risk}"
        )

        word1 = len(
            self.doc1_text.split()
        )

        word2 = len(
            self.doc2_text.split()
        )

        self.stats_label.config(
    text=
    f"Document 1 Words: {word1} | "
    f"Document 2 Words: {word2} | "
    f"Matched Segments: {len(self.matches)}"
)

        sent1 = extract_sentences(
            self.doc1_text
        )

        sent2 = extract_sentences(
            self.doc2_text
        )

        self.matches = sentence_matching(
    sent1,
    sent2
)

        self.stats_label.config(
    text=
    f"Document 1 Words: {word1} | "
    f"Document 2 Words: {word2} | "
    f"Matched Segments: {len(self.matches)}"
)

        self.display_matches()

        self.plot_similarity(
            similarity
        )
        print(len(sent1))
        print(len(sent2))

    def display_matches(self):

        self.match_box.delete(
            "1.0",
            tk.END
        )

        if len(self.matches) == 0:

            self.match_box.insert(
                tk.END,
                "No significant matches found."
            )

            return

        for i, match in enumerate(
                self.matches,
                start=1
        ):

            s1, s2, score = match

            self.match_box.insert(
                tk.END,
                f"\nMatch {i}\n"
            )

            self.match_box.insert(
                tk.END,
                f"Score: {score}%\n\n"
            )

            self.match_box.insert(
                tk.END,
                f"Document 1:\n{s1}\n\n"
            )

            self.match_box.insert(
                tk.END,
                f"Document 2:\n{s2}\n"
            )

            self.match_box.insert(
                tk.END,
                "\n" + "="*80 + "\n"
            )

    def plot_similarity(self, similarity):

        plt.figure(figsize=(6, 4))

        colors = ["green"]

        if similarity > 70:
            colors = ["red"]

        elif similarity > 40:
            colors = ["orange"]

        plt.bar(
        ["Similarity"],
        [similarity],
        color=colors
        )

        plt.ylim(0, 100)

        plt.ylabel("Percentage")

        plt.title(
        f"Similarity: {similarity:.2f}%"
        )

        plt.show()

            
    def export_csv(self):

        if len(self.matches) == 0:

            messagebox.showinfo(
                "Info",
                "No matches found."
            )

            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".csv"
        )

        if not file_path:
            return

        df = pd.DataFrame(
            self.matches,
            columns=[
                "Sentence 1",
                "Sentence 2",
                "Similarity"
            ]
        )

        df.to_csv(
            file_path,
            index=False
        )

        messagebox.showinfo(
            "Success",
            "CSV Exported"
        )

    def export_pdf(self):

        file_path = filedialog.asksaveasfilename(
            defaultextension=".pdf"
        )

        if not file_path:
            return

        doc = SimpleDocTemplate(
            file_path
        )

        styles = getSampleStyleSheet()

        content = []

        content.append(
            Paragraph(
                "AI Plagiarism Report",
                styles["Title"]
            )
        )

        content.append(
            Spacer(
                1,
                12
            )
        )

        content.append(
            Paragraph(
                self.result_label.cget(
                    "text"
                ),
                styles["Normal"]
            )
        )

        content.append(
            Paragraph(
                self.risk_label.cget(
                    "text"
                ),
                styles["Normal"]
            )
        )

        doc.build(
            content
        )

        messagebox.showinfo(
            "Success",
            "PDF Report Generated"
        )


if __name__ == "__main__":

    root = tb.Window(
        themename="darkly"
    )

    app = PlagiarismChecker(
        root
    )

    root.mainloop()
"""Tkinter GUI starter for assignment Task 1 medical spelling correction."""

from pathlib import Path
import tkinter as tk
from tkinter import ttk

from src.preprocess import tokenize_with_spans
from src.spell_corrector import SpellCorrector

MAX_CHARS = 500


class SpellCheckerApp:
    def __init__(self, root: tk.Tk, corrector: SpellCorrector) -> None:
        self.root = root
        self.corrector = corrector
        self.root.title("Medical NLP Spelling Correction System")

        self.issue_by_tag = {}
        self.sorted_vocab = sorted(corrector.vocab)

        self._build_ui()
        self._populate_dictionary(self.sorted_vocab)

    def _build_ui(self) -> None:
        frame = ttk.Frame(self.root, padding=12)
        frame.grid(row=0, column=0, sticky="nsew")
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)

        ttk.Label(frame, text="Text Editor (500 characters max)").grid(row=0, column=0, sticky="w")
        self.char_count_label = ttk.Label(frame, text=f"0/{MAX_CHARS}")
        self.char_count_label.grid(row=0, column=1, sticky="e")

        self.text_editor = tk.Text(frame, height=10, width=70, wrap="word")
        self.text_editor.grid(row=1, column=0, columnspan=2, sticky="nsew", pady=(4, 8))
        self.text_editor.bind("<KeyRelease>", self._on_text_change)

        check_btn = ttk.Button(frame, text="Check Spelling", command=self.check_spelling)
        check_btn.grid(row=2, column=0, sticky="w", pady=(0, 8))

        ttk.Label(frame, text="Suggestions (click highlighted words)").grid(row=3, column=0, sticky="w")
        self.suggestions_list = tk.Listbox(frame, height=8, width=70)
        self.suggestions_list.grid(row=4, column=0, columnspan=2, sticky="nsew", pady=(4, 8))

        ttk.Label(frame, text="Dictionary Search").grid(row=5, column=0, sticky="w")
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(frame, textvariable=self.search_var, width=30)
        search_entry.grid(row=5, column=1, sticky="e")
        search_entry.bind("<KeyRelease>", self._on_dictionary_search)

        self.dictionary_list = tk.Listbox(frame, height=12, width=70)
        self.dictionary_list.grid(row=6, column=0, columnspan=2, sticky="nsew", pady=(4, 0))

        frame.columnconfigure(0, weight=1)
        frame.columnconfigure(1, weight=1)
        frame.rowconfigure(1, weight=1)
        frame.rowconfigure(4, weight=1)
        frame.rowconfigure(6, weight=1)

        self.text_editor.tag_config("misspelled", foreground="red", underline=True)

    def _on_text_change(self, _event=None) -> None:
        text = self.text_editor.get("1.0", "end-1c")
        if len(text) > MAX_CHARS:
            self.text_editor.delete(f"1.0 + {MAX_CHARS} chars", "end")
            text = self.text_editor.get("1.0", "end-1c")
        self.char_count_label.config(text=f"{len(text)}/{MAX_CHARS}")

    def _populate_dictionary(self, words) -> None:
        self.dictionary_list.delete(0, "end")
        for w in words:
            self.dictionary_list.insert("end", w)

    def _on_dictionary_search(self, _event=None) -> None:
        query = self.search_var.get().strip().lower()
        if not query:
            self._populate_dictionary(self.sorted_vocab)
            return
        filtered = [w for w in self.sorted_vocab if query in w]
        self._populate_dictionary(filtered)

    def _clear_error_tags(self) -> None:
        for tag in list(self.issue_by_tag):
            self.text_editor.tag_delete(tag)
        self.issue_by_tag.clear()
        self.text_editor.tag_remove("misspelled", "1.0", "end")

    def show_suggestions(self, issue) -> None:
        self.suggestions_list.delete(0, "end")
        self.suggestions_list.insert("end", f"Word: {issue['token']} | Type: {issue['type']}")
        for item in issue["suggestions"]:
            line = f"{item['word']} | distance={item['distance']} | score={item['score']:.8f}"
            self.suggestions_list.insert("end", line)

    def check_spelling(self) -> None:
        self._clear_error_tags()
        self.suggestions_list.delete(0, "end")

        text = self.text_editor.get("1.0", "end-1c")
        tokens_with_spans = tokenize_with_spans(text)
        tokens = [t for t, _, _ in tokens_with_spans]

        if not tokens:
            self.suggestions_list.insert("end", "No text to analyze.")
            return

        issues = self.corrector.detect_and_suggest(tokens)
        if not issues:
            self.suggestions_list.insert("end", "No spelling issues detected.")
            return

        for idx, issue in enumerate(issues):
            token_index = issue["index"]
            _, start, end = tokens_with_spans[token_index]
            start_idx = f"1.0 + {start} chars"
            end_idx = f"1.0 + {end} chars"

            tag = f"issue_{idx}"
            self.issue_by_tag[tag] = issue
            self.text_editor.tag_add("misspelled", start_idx, end_idx)
            self.text_editor.tag_add(tag, start_idx, end_idx)
            self.text_editor.tag_bind(tag, "<Button-1>", lambda e, it=issue: self.show_suggestions(it))

        self.suggestions_list.insert("end", f"Detected {len(issues)} issue(s). Click highlighted words.")


def build_default_corrector() -> SpellCorrector:
    corpus_path = Path(__file__).resolve().parent / "data" / "corpus_sample.txt"
    return SpellCorrector.from_corpus(corpus_path)


if __name__ == "__main__":
    app_root = tk.Tk()
    app_root.geometry("950x700")
    spell_corrector = build_default_corrector()
    SpellCheckerApp(app_root, spell_corrector)
    app_root.mainloop()

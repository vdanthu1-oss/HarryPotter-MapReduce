# mr_nonenglish.py
# DOB: 2004-08-10
#Name:Krishnam raju

import re
from mrjob.job import MRJob
from mrjob.step import MRStep
from spellchecker import SpellChecker

WORD_RE = re.compile(r"[A-Za-z']+")

class MRNonEnglish(MRJob):

    def configure_args(self):
        super().configure_args()
        self.add_passthru_arg("--minlen", type=int, default=3)

    def mapper_init(self):
        self.spell = SpellChecker(language="en")

    def steps(self):
        return [
            MRStep(
                mapper_init=self.mapper_init,
                mapper=self.mapper_nonenglish,
                combiner=self.combiner_sum,
                reducer=self.reducer_sum
            )
        ]

    def mapper_nonenglish(self, _, line):
        for w in WORD_RE.findall(line):
            token = w.lower().strip("'")

            if len(token) < self.options.minlen:
                continue

            # Ignore contraction fragments
            if token in {"didn", "wouldn", "couldn", "shouldn",
                         "wasn", "weren", "isn", "aren",
                         "don", "doesn", "haven", "hasn", "hadn"}:
                continue

            # Ignore fragments without vowels
            if not any(v in token for v in "aeiou"):
                continue

            if token in self.spell.unknown([token]):
                yield token, 1

    def combiner_sum(self, word, counts):
        yield word, sum(counts)

    def reducer_sum(self, word, counts):
        yield word, sum(counts)


if __name__ == "__main__":
    MRNonEnglish.run()
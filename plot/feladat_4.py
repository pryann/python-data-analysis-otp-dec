from collections import Counter
from os import path

from matplotlib import pyplot as plt
import pandas as pd


def count_language_numbers(df):
    number_counter = Counter()
    for response in df["LanguageWorkedWith"].dropna():
        number_counter[len(response.split(";"))] += 1

    return number_counter


def plot_language_numbers(number_counter):
    numbers, respondents = zip(*sorted(number_counter.items()))

    plt.bar(numbers, respondents)
    plt.title("How many languages does a developer work with?")
    plt.xlabel("Number of languages")
    plt.ylabel("Number of respondents")
    plt.xticks(numbers)
    plt.tight_layout()
    plt.savefig("survey_language_count.svg")
    plt.show()


if __name__ == "__main__":
    df = pd.read_csv(path.join("files", "survey_light.csv"))
    number_count = count_language_numbers(df)
    plot_language_numbers(number_count)

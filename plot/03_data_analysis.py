from collections import Counter
from os import path

from matplotlib import pyplot as plt
import pandas as pd


def count_languages(df):
    language_counter = Counter()
    for response in df["LanguageWorkedWith"].dropna():
        language_counter.update(response.split(";"))

    return language_counter


def plot_languages(language_counter, top_n=10):
    top = language_counter.most_common(top_n)[::-1]
    languages, popularity = zip(*top)

    plt.barh(languages, popularity)
    plt.title(f"Most {top_n} popular programming languages")
    plt.xlabel("Number of people who use it")
    plt.ylabel("Pragramming language")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    df = pd.read_csv(path.join("files", "survey_light.csv"))
    lang_count = count_languages(df)
    plot_languages(lang_count)

    # inventory = Counter()
    # inventory.update({"xp": 2000, "gold": 100, "potion": 2})
    # print(inventory)
    # inventory.update({"xp": 500, "gold": -100, "gem": 2})
    # print(inventory)

import re
import pandas as pd

DATABASE_FILE = "software_skills.csv"


def load_skill_database():
    df = pd.read_csv(DATABASE_FILE)

    required_columns = [
        "Title",
        "Workplace Example",
        "Hot Technology",
        "In Demand"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns in database: {missing_columns}"
        )

    df = df.dropna(subset=["Workplace Example"])

    df["Workplace Example"] = (
        df["Workplace Example"]
        .astype(str)
        .str.strip()
    )

    return df


def get_technology_list():
    df = load_skill_database()

    technologies = (
        df["Workplace Example"]
        .drop_duplicates()
        .tolist()
    )

    return technologies


def extract_skills(text):
    technologies = get_technology_list()

    found_skills = []

    text = text.lower()

    for technology in technologies:
        technology_lower = technology.lower()

        pattern = r"(?<!\w)" + re.escape(technology_lower) + r"(?!\w)"

        if re.search(pattern, text):
            found_skills.append(technology)

    return sorted(set(found_skills))
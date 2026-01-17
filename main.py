from pathlib import Path

# -----------------------------
# Paths setup
# -----------------------------
BASE_DIR = Path(__file__).parent
INPUT_FILE = BASE_DIR / "input_posts.txt"
OUTPUT_DIR = BASE_DIR / "output"

# Create output folder if it doesn't exist
OUTPUT_DIR.mkdir(exist_ok=True)

# -----------------------------
# Read and clean input posts
# -----------------------------
def read_posts(file_path):
    """
    Reads raw posts from a text file.
    Returns a list of cleaned, lowercase, non-empty lines.
    """
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            lines = file.readlines()
        cleaned_text = [line.lower().strip() for line in lines if line.strip()]
        return cleaned_text

    except FileNotFoundError:
        print("File not found!")
        return []

# -----------------------------
# Extract hashtags from posts
# -----------------------------
def extract_hashtags(posts):
    """
    Extracts hashtags from a list of posts.
    Returns a list of hashtags.
    """
    hashtags = []
    for post in posts:
        words = post.split()
        for word in words:
            if word.startswith("#"):
                clean_word = word.strip(".,!?;:")
                hashtags.append(clean_word)
    return hashtags

# -----------------------------
# Count hashtag frequency
# -----------------------------
def count_hashtags(hashtags):
    """
    Counts frequency of each hashtag.
    Returns a dictionary {hashtag: count}.
    """
    hashtag_count = {}
    for tag in hashtags:
        hashtag_count[tag] = hashtag_count.get(tag, 0) + 1
    return hashtag_count

# -----------------------------
# Save hashtag list with counts
# -----------------------------
def save_hashtags(count_tags, output_dir):
    """
    Saves hashtag frequency report to hashtags.txt.
    """
    file_path = output_dir / "hashtags.txt"
    with open(file_path, "w", encoding="utf-8") as f:
        f.write("tag : count\n")
        for tag, count in count_tags.items():
            f.write(f"{tag}: {count}\n")

# -----------------------------
# Save summary report
# -----------------------------
def save_summary(posts, count_tags, output_dir):
    """
    Saves summary statistics:
    total posts, total hashtags, most common hashtag.
    """
    file_path = output_dir / "summary.txt"

    total_posts = len(posts)
    total_hashtags = sum(count_tags.values())

    if count_tags:
        top_tag = max(count_tags, key=count_tags.get)
        top_count = count_tags[top_tag]
    else:
        top_tag = "None"
        top_count = 0

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(f"Total posts: {total_posts}\n")
        f.write(f"Total hashtags: {total_hashtags}\n")
        f.write(f"Most common hashtag: {top_tag} ({top_count})\n")

# -----------------------------
# Main execution
# -----------------------------
def main():
    posts = read_posts(INPUT_FILE)
    hashtags = extract_hashtags(posts)
    count_tags = count_hashtags(hashtags)

    save_hashtags(count_tags, OUTPUT_DIR)
    save_summary(posts, count_tags, OUTPUT_DIR)

    print("Content Insight Summarizer completed successfully.")

# -----------------------------
# Run script
# -----------------------------
if __name__ == "__main__":
    main()

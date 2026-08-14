#start
import nltk
nltk.download('stopwords')
nltk.download('vader_lexicon')

def get_text():
    a = (input("Would you like to enter the text manually or read it from a file? (Enter 'manual' or 'file'): ")).lower()
    print(a)

    if(a == "manual"):
        lines = []

        while True:
            line = input("Enter text (blank to finish): ")

            if line == "":
                break

            lines.append(line)

        text = "\n".join(lines)
        print("You entered:", text)
        return text, None
    elif(a == "file"):
        file_name= input("Please enter the name of the text file(.txt): ")
        text = load_file(file_name)
        return text, file_name
    else:
        print("Invalid option, please enter 'manual' or 'file'.")
        return get_text()  # Call again to prompt the user for input if they entered an invalid option 

 

def load_file(file_name):
    try:
        with open(file_name, 'r') as file:
            text = file.read()
            print("Text parsed from file:", text)
            return text
    except FileNotFoundError:
        print("File not found.")
    except Exception as e:
        print("An error occurred while reading the file:", e)

def clean_text(text):
    text = text.lower()  # lowercase
    text = ''.join(char for char in text if char.isalnum() or char.isspace()) # remove punctuation
    text = ' '.join(text.split())  # remove extra whitespace
    print("\nCleaned text: \n", text)
    return text
    

def tokenize_text(text):
    words = text.split()  # split by whitespace
    print("\nTokenized text: \n", words)
    return words
    

def remove_stopwords(tokenized_text):
    from nltk.corpus import stopwords

    stop_words = set(stopwords.words('english'))
    filtered = [word for word in tokenized_text if word not in stop_words]
    print("\nFiltered text: \n", filtered)
    return filtered

def calculate_statistics(filtered_text):
    count = len(filtered_text)
    unique_words = len(set(filtered_text))
    char_count = sum(len(word) for word in filtered_text)
    average_word_length = char_count / count if count else 0
    longest_word = max(filtered_text, key=len) if filtered_text else ''
    shortest_word = min(filtered_text, key=len) if filtered_text else ''

    print("\nStatistics:")
    print('Total words:', count)
    print('Unique words:', unique_words)
    print('Total characters:', char_count)
    print('Average word length:', round(average_word_length, 2))
    print('Longest word:', longest_word)
    print('Shortest word:', shortest_word)
    return {
        'total_words': count,
        'unique_words': unique_words,
        'total_characters': char_count,
        'average_word_length': round(average_word_length, 2),
        'longest_word': longest_word,
        'shortest_word': shortest_word,
    }


def analyze_frequency(filtered_text):
    word_counts = {}
    for word in filtered_text:
        word_counts[word] = word_counts.get(word, 0) + 1

    most_common = sorted(word_counts.items(), key=lambda item: item[1], reverse=True)[:10]

    print("\nFrequency counts:")
    for word, count in most_common:
        print(f"{word}: {count}")
    return word_counts


def analyze_sentiment(filtered_text):
    from nltk.sentiment import SentimentIntensityAnalyzer
    sia = SentimentIntensityAnalyzer()
    text = ' '.join(filtered_text)
    sentiment_score = sia.polarity_scores(text)

    print("\nSentiment analysis:")
    print('Positive:', sentiment_score['pos'])
    print('Negative:', sentiment_score['neg'])
    print('Neutral:', sentiment_score['neu'])
    print('Compound:', sentiment_score['compound'])
    return sentiment_score

def generate_report(statistics, frequency_counts, sentiment_score):
    report_lines = []
    report_lines.append('--- Text Analysis Report ---')
    # Statistics
    report_lines.append('\nStatistics:')
    report_lines.append(f"Total words: {statistics.get('total_words')}")
    report_lines.append(f"Unique words: {statistics.get('unique_words')}")
    report_lines.append(f"Total characters: {statistics.get('total_characters')}")
    report_lines.append(f"Average word length: {statistics.get('average_word_length')}")
    report_lines.append(f"Longest word: {statistics.get('longest_word')}")
    report_lines.append(f"Shortest word: {statistics.get('shortest_word')}")

    # Frequency
    report_lines.append('\nTop frequencies:')
    most_common = sorted(frequency_counts.items(), key=lambda item: item[1], reverse=True)[:10]
    for word, count in most_common:
        report_lines.append(f"{word}: {count}")

    # Sentiment
    report_lines.append('\nSentiment:')
    report_lines.append(f"Positive: {sentiment_score.get('pos')}")
    report_lines.append(f"Negative: {sentiment_score.get('neg')}")
    report_lines.append(f"Neutral: {sentiment_score.get('neu')}")
    report_lines.append(f"Compound: {sentiment_score.get('compound')}")

    report = '\n'.join(report_lines)
    print('\n' + report)
    return report

def save_report(report, source_file=None):
    """Save report to source_file if provided, otherwise print to terminal."""
    if source_file:
        try:
            with open(source_file, 'w', encoding='utf-8') as f:
                f.write(report)
            print(f"\nReport saved to {source_file}")
        except Exception as e:
            print("Failed to save report:", e)
            print('\nReport:\n')
            print(report)
    else:
        print('\nReport (no source file provided):\n')
        print(report)

def main():
    text, source_file = get_text()
    cleaned_text = clean_text(text)
    tokenized_text = tokenize_text(cleaned_text)
    filtered_text = remove_stopwords(tokenized_text)
    stats = calculate_statistics(filtered_text)
    freq = analyze_frequency(filtered_text)
    sentiment = analyze_sentiment(filtered_text)
    report = generate_report(stats, freq, sentiment)
    save_report(report, source_file)
    
main()
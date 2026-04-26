import argparse
import requests

def translate_text(text, target_language):
    url = "https://translation.googleapis.com/language/translate/v2"
    params = {
        'q': text,
        'target': target_language,
        'key': 'YOUR_API_KEY'
    }
    response = requests.get(url, params=params)
    if response.status_code == 200:
        return response.json()['data']['translations'][0]['translatedText']
    else:
        raise Exception(f"Error: {response.status_code} - {response.text}")

def main():
    parser = argparse.ArgumentParser(description="CLI translator using free API")
    parser.add_argument("text", help="The text to translate")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    parser.add_argument("--output", type=argparse.FileType('w'), default="translated.txt", help="Output file")
    args = parser.parse_args()

    try:
        translated_text = translate_text(args.text, 'en')
        if args.json:
            output_data = {'original': args.text, 'translated': translated_text}
            args.output.write(json.dumps(output_data, indent=4))
        else:
            args.output.write(translated_text)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
import os
import re
import math

def perform_humanization(text, tone='simple', length_type='medium'):
    """
    Placeholder logic for humanizing AI text.
    In a real-world scenario, you could integrate the OpenAI API here.
    """
    # Simple rule-based rewriting for educational purposes
    
    # 1. Replace complex/AI words with simpler ones
    replacements = {
        r'\butilize\b': 'use',
        r'\butilizations\b': 'uses',
        r'\bleverage\b': 'use',
        r'\bfacilitate\b': 'help',
        r'\bmoreover\b': 'also',
        r'\bconsequently\b': 'so',
        r'\bcommence\b': 'start',
        r'\bterminate\b': 'end',
        r'\belucidate\b': 'explain',
        r'\bendeavor\b': 'try',
        r'\bin the event that\b': 'if',
        r'\bpertaining to\b': 'about',
        r'\bthereby\b': 'so',
        r'\bfurthermore\b': 'plus',
        r'\bcognizant\b': 'aware',
        r'\bindispensable\b': 'important',
        r'\boptimal\b': 'best',
        r'\bsynergy\b': 'teamwork',
        r'\bparadigm\b': 'model',
        r'\btestament\b': 'proof',
        r'\btapestry\b': 'mix',
        r'\bdelve into\b': 'look into',
        r'\bfoster\b': 'encourage',
        r'\bcrucial\b': 'important',
        r'\binterconnected\b': 'linked',
        r'\bnavigating\b': 'going through',
        r'\bin conclusion\b': 'to sum up',
        r'\bmultifaceted\b': 'complex',
        r'\bmitigate\b': 'reduce',
        r'\bparamount\b': 'key',
        r'\bcatalyst\b': 'drive',
        r'\bseamlessly\b': 'smoothly',
        r'\btransformative\b': 'huge',
        r'\bintegrate\b': 'combine',
        r'\bcomprehensive\b': 'full',
        r'\bamplifies\b': 'boosts',
        r'\bdemystify\b': 'explain clearly',
        r'\bnotably\b': 'especially',
        r'\bdo not\b': 'don\'t',
        r'\bcannot\b': 'can\'t',
        r'\bis not\b': 'isn\'t',
        r'\bare not\b': 'aren\'t',
        r'\bI am\b': 'I\'m',
        r'\bthey are\b': 'they\'re',
        r'\bit is\b': 'it\'s',
        r'\bwe are\b': 'we\'re',
        r'\byou are\b': 'you\'re',
        r'\bwill not\b': 'won\'t',
        r'\bhave not\b': 'haven\'t',
        r'\bhas not\b': 'hasn\'t',
    }
    
    humanized = text
    for complex_word, simple_word in replacements.items():
        humanized = re.sub(complex_word, simple_word, humanized, flags=re.IGNORECASE)
    
    # Adjust based on tone
    prefix = ""
    if tone == 'professional':
        prefix = "Here is the revised professional text:\n\n"
        humanized = humanized.replace("use", "utilize") # Add a bit of professionalism back
    elif tone == 'friendly':
        prefix = "Hey there! Here is your text, made a bit friendlier:\n\n"
    elif tone == 'student':
        prefix = "Got it! Here is the simplified text for easy studying:\n\n"
    elif tone == 'formal':
        prefix = "Please find the formalized text below:\n\n"
    else:  # simple
        prefix = ""
        
    humanized = prefix + humanized
    
    # Adjust based on length (very basic simulation padding/truncation)
    sentences = humanized.split('.')
    if length_type == 'short':
        # Keep first half
        kept_sentences = sentences[:(len(sentences) + 1) // 2]
        humanized = '. '.join(kept_sentences).strip()
        if humanized and not humanized.endswith('.'):
            humanized += '.'
    elif length_type == 'detailed':
        # Just an example of expanding text
        humanized += " This provides a comprehensive overview of the aforementioned subjects ensuring all necessary details are thoroughly covered."

    # ----- Optional OpenAI Integration -----
    API_KEY = os.getenv('OPENAI_API_KEY')
    if API_KEY and API_KEY.strip() and API_KEY != "your-api-key-here":
        try:
            from openai import OpenAI
            client = OpenAI(api_key=API_KEY)
            
            prompt = f"Humanize the following text, making it sound entirely natural, conversational, and easy to read. Tone: {tone}. Length constraint: {length_type}.\n\nText:\n{text}"
            
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a professional writing assistant that excels at making AI-generated text sound natural and human-like."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=1000
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"OpenAI API Error: {e}")
            # Fall back to rule-based method if API call fails
    # ---------------------------------------
    
    return humanized

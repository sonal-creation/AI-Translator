from flask import Flask, render_template, request
from deep_translator import GoogleTranslator
from langdetect import detect
from nltk.corpus import wordnet
import nltk

nltk.download("wordnet")

app=Flask(__name__)

@app.route("/", methods=['GET', 'POST'])
def translate_text():
    translated_text=""
    text=""
    synonyms=[]
    text_in_english=""
    if request.method=='POST':
        text=request.form.get('text', '').strip()
        lang=request.form.get('language', default='en')
        if text:
            try:
                translated_text=GoogleTranslator(source="auto", target=lang).translate(text)
                detecting_language=detect(text)
                if detecting_language !="en":
                    text_in_english=GoogleTranslator(source='auto', target='en').translate(text)
                else:
                    text_in_english=text
                
                for word in wordnet.synsets(text_in_english,lang='eng'):
                    for lemma in word.lemmas():
                        if lemma.name() not in synonyms:
                            synonyms.append(lemma.name())

                if not synonyms:
                    synonyms=["No synonyms found in english"]

            except:
                translated_text="Error"
                synonyms=['error fetching synonyms']

    return render_template("index.html", text=text, translated_text=translated_text,synonyms=synonyms)
    
if __name__=="__main__":
    app.run(debug=True)
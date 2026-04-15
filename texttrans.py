#pip install googletrans=4.0.0rc1
from googletrans import Translator
text="Hello,Good Morning Have a nice day"
translator=Translator()
translated=translator.translate(text, src='en', dest='ta')
print("Tamil Translation:", translated.text)
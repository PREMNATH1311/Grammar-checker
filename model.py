import language_tool_python
from textblob import TextBlob

# tool=language_tool_python.LanguageTool('en-US')


class SpellCheckerModule:
    def __init__(self, lang='en-US'):
        self.spell_check=TextBlob("")
        self.tool = None
        try:
            self.tool = language_tool_python.LanguageTool(lang)
        except Exception as e:
            # language_tool_python may fail if Java is missing or other issues
            self.tool = None
            self._ltool_error = e


    def correct_spell(self,text):
        words=text.split()
        corrected_words=[]

        for word in words:
            corrected_word=str(TextBlob(word).correct())
            corrected_words.append(corrected_word)
        return " ".join(corrected_words)

    def correct_grammer(self,text):
        if not self.tool:
            raise RuntimeError(
                "LanguageTool not available. Ensure you installed language-tool-python and have Java installed. "
                f"Underlying error: {getattr(self, '_ltool_error', None)}"
            )
        issues = []
        matches = self.tool.check(text)  # list of Match objects
        for m in matches:
            issues.append({
                "offset": m.offset,
                "length": m.errorLength,
                "message": m.message,
                "replacements": m.replacements,  # suggested replacements (may be empty)
                "context": text[max(0, m.offset - 20): m.offset + m.errorLength + 20]
            })

        corrected = language_tool_python.utils.correct(text, matches)
        return corrected
#
# text="He go to school yesterday and write math exam."
# match=tool.check(text)
#
# corrected=language_tool_python.utils.correct(text,match)
# print("Original:",text)
# print("Corrected",corrected)
if __name__=="__main__":
    obj=SpellCheckerModule()
    message="Hello world. I learn mashine learning, when i going to college."
    print(obj.correct_grammer(message))
    print(obj.correct_spell(message))
from deep_translator import GoogleTranslator

languages = GoogleTranslator().get_supported_languages(as_dict=True)

language_names = list(languages.keys())
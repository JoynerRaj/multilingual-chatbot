from deep_translator import GoogleTranslator


def translate_to_english(text, source_lang):
    try:
        translated = GoogleTranslator(
            source=source_lang,
            target='en'
        ).translate(text)

        return translated

    except Exception as e:
        return f"Translation Error: {str(e)}"


def translate_from_english(text, target_lang):
    try:
        translated = GoogleTranslator(
            source='en',
            target=target_lang
        ).translate(text)

        return translated

    except Exception as e:
        return f"Translation Error: {str(e)}"


def process_translation(
    user_input,
    detected_language,
    ai_response
):

    if detected_language == "unknown":

        return {
            "success": False,
            "error": "Language could not be detected"
        }

    english_text = translate_to_english(
        user_input,
        detected_language
    )

    translated_response = translate_from_english(
        ai_response,
        detected_language
    )

    return {
        "success": True,

        "data": {

            "original_text": user_input,

            "detected_language": detected_language,

            "translated_to_english": english_text,

            "ai_response_english": ai_response,

            "translated_back": translated_response
        }
    }
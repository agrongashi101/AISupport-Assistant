import ollama
import markdown


def ask_ai(question, mode):

    if mode == "coding":

        system_prompt = (
            "You are a coding assistant. "
            "Always format code using markdown code blocks."
        )

    else:

        system_prompt = (
            "You are a helpful customer support assistant."
        )


    response = ollama.chat(
        model="phi3",
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": question
            }
        ]
    )

    raw_answer = response["message"]["content"]

    html_answer = markdown.markdown(
        raw_answer,
        extensions=["fenced_code"]
    )

    return html_answer
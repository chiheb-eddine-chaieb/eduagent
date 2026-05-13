from llm import ask_llm
from tools import search_wikipedia


def choose_action(user_request):

    request = user_request.lower()

    if "quiz" in request:
        return "quiz"

    elif "résume" in request or "resume" in request:
        return "summary"

    elif "wikipedia" in request or "cherche" in request:
        return "wiki"

    else:
        return "general"


def generate_quiz(topic):

    return f"""
1. Qu'est-ce que {topic} ?
2. Donnez une définition simple.
3. Quel est le rôle principal de ce concept ?
"""


def summarize_text(text):

    return "Résumé : " + text[:150]


def run_agent(user_request):

    action = choose_action(user_request)

    if action == "quiz":

        result = generate_quiz(user_request)

        decision = "J'ai choisi le tool Quiz car la demande contient le mot 'quiz'."

    elif action == "summary":

        result = summarize_text(user_request)

        decision = "J'ai choisi le tool Résumé car la demande contient 'résume'."

    elif action == "wiki":

        result = search_wikipedia(user_request)

        decision = "J'ai utilisé Wikipédia comme tool externe."

    else:

        result = ask_llm(user_request)

        decision = "J'ai utilisé le LLM pour répondre."

    final_response = f"""
🧠 Décision de l'agent :
{decision}

📌 Action choisie :
{action}

💬 Réponse :
{result}
"""

    return final_response
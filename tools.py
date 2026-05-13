import wikipedia
def search_wikipedia(topic):
    try:
        return wikipedia.summary(topic,sentences=3)
    except:
        return "Echéc lors de la recherche Wikipedia"

def summarize_text(text):
    if len(text.strip())==0:
        return "Il n'y a aucun texte à résumer ! Remplissez avec votre texte pour vous aider.😊"
    return "résumé simple : " + text[:200] + "..."
def generate_quiz(topic):
    if len(topic.strip())==0:
        return "Erreur : Aucun sujet donné pour le quiz. 🤔"
    quiz = [
        f"1. Qu'est-ce que {topic} ?" ,
        f"2. Donnez un exemple de  {topic} ?" ,
        f"3. Quelle est une limite de {topic} ?"
        ]
    return "\n".join(quiz)
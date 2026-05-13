from agent import run_agent
print("Bienvenue à votre Agent IA EduAgent")
print("----> Tapez 'fermer' pour quitter ❌")
print("Qu'est ce que nous pouvons vouz aidé 😊 ? ")
while True:
    user_request=input()
    if user_request.lower()=="fermer":
        print("Fin du programme ")
        break
    response=run_agent(user_request)
    print(response)
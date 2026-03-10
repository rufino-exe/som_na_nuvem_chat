from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher

# Base de dados com soluções para cada tipo de problema
BASE_DE_DADOS = {
    "acesso": {
        "descricao": "Problema de acesso à conta",
        "solucoes": [
            "1. Acesse https://somnanuevem.com/recuperar-senha e clique em 'Esqueci minha senha'.",
            "2. Digite o e-mail cadastrado e aguarde o link de redefinição.",
            "3. Verifique também sua caixa de spam.",
            "4. Se o problema persistir, acesse: https://somnanuevem.com/ajuda/acesso",
        ],
        "artigo": "https://somnanuevem.com/ajuda/acesso",
    },
    "plano": {
        "descricao": "Dúvidas sobre planos e assinatura",
        "solucoes": [
            "1. Acesse sua conta em https://somnanuevem.com/minha-conta.",
            "2. Vá em 'Assinatura' para ver ou alterar seu plano.",
            "3. Planos disponíveis: Individual (R$19,90/mês), Duo (R$26,90/mês), Família (R$34,90/mês), Anual (R$179,90/ano).",
            "4. Para cancelar, clique em 'Cancelar assinatura' nas configurações.",
        ],
        "artigo": "https://somnanuevem.com/ajuda/planos",
    },
    "tecnico": {
        "descricao": "Problema técnico no aplicativo",
        "solucoes": [
            "1. Feche completamente o aplicativo e abra novamente.",
            "2. Verifique sua conexão com a internet.",
            "3. Limpe o cache do app: Configurações > Apps > Som na Nuvem > Limpar Cache.",
            "4. Desinstale e reinstale o aplicativo.",
            "5. Se ainda não funcionar, acesse: https://somnanuevem.com/ajuda/tecnico",
        ],
        "artigo": "https://somnanuevem.com/ajuda/tecnico",
    },
}

# Mapeamento de intents para categorias da base de dados
MAPEAMENTO_INTENTS = {
    "problema_acesso": "acesso",
    "problema_plano": "plano",
    "problema_tecnico": "tecnico",
}


class ActionFornezerSuporte(Action):

    def name(self) -> Text:
        return "action_fornecer_suporte"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[Dict[Text, Any]]:

        # Descobrir qual foi a intent mais recente do usuário
        intent_atual = tracker.get_intent_of_latest_message()

        # Descobrir a categoria do problema
        categoria = MAPEAMENTO_INTENTS.get(intent_atual, None)

        if categoria and categoria in BASE_DE_DADOS:
            info = BASE_DE_DADOS[categoria]

            # Montar a resposta com as soluções
            mensagem = f"Entendi! Parece que você tem um problema de **{info['descricao']}**.\n\n"
            mensagem += "Aqui estão as soluções recomendadas:\n\n"
            for passo in info["solucoes"]:
                mensagem += f"{passo}\n"
            mensagem += f"\n📖 Artigo completo: {info['artigo']}"

            dispatcher.utter_message(text=mensagem)

            # Perguntar se o problema foi resolvido
            dispatcher.utter_message(
                text="Isso resolveu o seu problema? Se não, posso te encaminhar para um atendente humano. 😊"
            )

        else:
            # Não identificou a categoria — encaminhar para atendente
            dispatcher.utter_message(
                text="Não consegui identificar exatamente o seu problema. "
                     "Vou te encaminhar para um atendente humano que poderá te ajudar melhor. 👤\n"
                     "Por favor, aguarde um momento..."
            )

        return []
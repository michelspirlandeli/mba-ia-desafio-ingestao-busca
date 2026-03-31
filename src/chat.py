import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from search import search_prompt

load_dotenv()


def get_llm() -> ChatOpenAI:
    return ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0,
    )


def answer(question: str, llm: ChatOpenAI) -> str:
    prompt = search_prompt(question)
    response = llm.invoke(prompt)
    return response.content


def main():
    print("=" * 50)
    print("🤖 Chat com PDF — LangChain + pgVector + OpenAI")
    print("   Digite 'sair' para encerrar")
    print("=" * 50)
    print()

    llm = get_llm()

    while True:
        try:
            question = input("PERGUNTA: ").strip()

            if question.lower() in ["sair", "exit", "quit"]:
                print("Até logo!")
                break

            if not question:
                continue

            print("RESPOSTA:", answer(question, llm))
            print()

        except KeyboardInterrupt:
            print("\nAté logo!")
            break


if __name__ == "__main__":
    main()
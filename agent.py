import os

from dotenv import load_dotenv
from langchain.agents import create_openai_tools_agent, AgentExecutor
from langchain.memory import ConversationSummaryBufferMemory
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import SystemMessage
from langchain_openai import ChatOpenAI

from tools import get_movie_by_title, get_movie_rating, search_movies
from util import load_prompt

load_dotenv()


def build_prompt() -> ChatPromptTemplate:
  system_prompt = load_prompt("system_prompt")
  return ChatPromptTemplate.from_messages(
      [
        SystemMessage(content=system_prompt),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human", "{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad"),
      ]
  )


def agent_executor() -> AgentExecutor:
  openai_api_key = os.getenv("OPENAI_API_KEY")
  if not openai_api_key:
    raise ValueError("OPENAI_API_KEY не найден. Укажите ключ в .env файле.")

  llm = ChatOpenAI(
      model="gpt-5",
      temperature=0.2,
      api_key=openai_api_key,
  )

  tools = [get_movie_by_title, search_movies, get_movie_rating]
  prompt = build_prompt()

  agent = create_openai_tools_agent(
      llm=llm,
      tools=tools,
      prompt=prompt,
  )

  memory = ConversationSummaryBufferMemory(
      llm=llm,
      memory_key="chat_history",
      return_messages=True,
      max_token_limit=1000,
  )

  return AgentExecutor(
      agent=agent,
      tools=tools,
      memory=memory,
      verbose=True,
      handle_parsing_errors=True,
  )


def main() -> None:
  executor = agent_executor()
  print("Киноманьяк запущен. Напишите 'exit' для выхода.")

  while True:
    user_input = input("\nВы: ").strip()
    if user_input.lower() in {"exit", "quit", "q"}:
      print("Киноманьяк: До встречи! Приятного просмотра.")
      break

    if not user_input:
      print("Киноманьяк: Введите вопрос о кино.")
      continue

    try:
      result = executor.invoke({"input": user_input})
      print(
        f"Киноманьяк: {result.get('output', 'Не удалось сформировать ответ.')}")
    except Exception as exc:
      print(f"Киноманьяк: Произошла ошибка при обработке запроса: {exc}")


if __name__ == "__main__":
  main()

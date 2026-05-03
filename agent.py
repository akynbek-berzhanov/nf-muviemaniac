import os

from dotenv import load_dotenv
from langchain.agents import create_openai_functions_agent, create_openai_tools_agent, AgentExecutor
from langchain.memory import ConversationBufferMemory, ConversationSummaryBufferMemory
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import SystemMessage
from langchain_openai import ChatOpenAI

from tools import get_movie_by_title, get_movie_rating, search_movies
from util import load_config, load_prompt

load_dotenv()


def resolve_provider(config: dict) -> str:
  provider = config.get("provider", "cloud")
  if provider not in {"cloud", "local"}:
    raise ValueError("Неверный provider в resources/config.json. Используйте: cloud или local.")
  return provider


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


def build_llm(provider: str, config: dict) -> ChatOpenAI:
  cloud_cfg = config.get("cloud", {})
  local_cfg = config.get("local", {})

  if provider == "cloud":
    openai_api_key = os.getenv("OPENAI_API_KEY")
    if not openai_api_key:
      raise ValueError("OPENAI_API_KEY не найден. Укажите ключ в .env файле.")
    llm = ChatOpenAI(
      model=cloud_cfg.get("model", "gpt-5"),
      temperature=cloud_cfg.get("temperature", 0.2),
      api_key=openai_api_key,
    )
  elif provider == "local":
    llm = ChatOpenAI(
      model=local_cfg.get("model", "hf.co/bartowski/Llama-3.2-3B-Instruct-uncensored-GGUF:Q4_K_M"),
      temperature=local_cfg.get("temperature", 0.2),
      base_url=local_cfg.get("base_url", "http://localhost:11434/v1"),
      api_key=local_cfg.get("api_key", "ollama"),
    )
  return llm


def build_agent(provider: str, llm: ChatOpenAI, tools: list, prompt: ChatPromptTemplate):
  if provider == "cloud":
    return create_openai_tools_agent(
      llm=llm,
      tools=tools,
      prompt=prompt,
    )
  return create_openai_functions_agent(
    llm=llm,
    tools=tools,
    prompt=prompt,
  )


def build_memory(provider: str, llm: ChatOpenAI, config: dict):
  memory_cfg = config.get("memory", {})

  if provider == "cloud":
    return ConversationSummaryBufferMemory(
      llm=llm,
      memory_key="chat_history",
      return_messages=True,
      max_token_limit=memory_cfg.get("max_token_limit", 1000),
    )
  return ConversationBufferMemory(
    memory_key="chat_history",
    return_messages=True,
  )


def agent_executor() -> AgentExecutor:
  config = load_config()
  provider = resolve_provider(config)
  llm = build_llm(provider, config)
  tools = [get_movie_by_title, search_movies, get_movie_rating]
  prompt = build_prompt()
  agent = build_agent(provider, llm, tools, prompt)
  memory = build_memory(provider, llm, config)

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

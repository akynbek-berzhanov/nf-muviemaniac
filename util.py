import json


def load_prompt(name):
  with open("resources/prompts/" + name + ".txt", "r", encoding="utf8") as file:
    return file.read()


def load_config():
  with open("resources/config.json", "r", encoding="utf8") as file:
    return json.load(file)

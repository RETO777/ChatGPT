from scratchattach.Pythonclient import ScratchCloudConnection
from gpt4all import GPT4ALL

username = "Xengie"
project_id = "1206923690"
cloud = ScratchCloudConnection(project_id, username)
cloud.connect()

model = GPT4ALL("gpt4all-lora-quantized.bin")

def generate_response(question):
  return model.generate(qestion)

@cloud.on("set")
def on_variable_change(var_name, value):
  if var_name == "question":
    response = generate_response(value)
    cloud.set("response", response)

cloud.loop()

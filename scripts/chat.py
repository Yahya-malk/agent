from prompt_toolkit import prompt
import json
from tool.tools import write_text,append_text
from dotenv import load_dotenv
import os
import anthropic
from prompt_toolkit.styles import Style
from rag.rag import Rag
from pathlib import Path
load_dotenv()
KEY=os.getenv('anthropic_key')
RAG=os.getenv('rag')
client=anthropic.Anthropic(api_key=KEY)
rag=Rag([RAG])
print('rag_loaded')
PROJECT_ROOT = Path(__file__).parent
os.chdir(PROJECT_ROOT)
rag.load(0)
style = Style.from_dict({
    'prompt': '#00aa00 bold',  # Green and bold
    'question': '#0088ff bold',  # Blue and bold
})
def get_answer(prompt):
     
    response = client.messages.create(
    model="claude-3-haiku-20240307",
    max_tokens=100,
    messages=[{"role": "user", "content": prompt}]
    )
    answer=response.content[0].text
    return answer
def main():
    name=prompt('session name?? ', style=style)
    
    while True:
        try:
            user_input = prompt("You: ")
            if user_input == "@exit":
                a=prompt('Save session? [n] ', style=style)
                if a == 'y':
                    rag.save_session(name)
                    break
                else :
                    break
            elif user_input =='@session' :
                name=prompt('which session ?',style=style)
                var=name
                if not os.path.exists(f'memory/session_{var}.txt') :
                    
                    print(f"Assistant: the session {var} don t exist !")
                else :
                    rag.load_session(name)
                    print('Assistant: session loaded !')
            else :
                
                response = rag.prompt(user_input,get_answer)

                rep=response.strip()
                if rep.startswith('{') and '"tool"' in rep:
                    paquet=json.loads(rep)
                    tool=paquet['tool']
                    args=paquet['args']
                    result=globals()[tool](**args)
                else :    
                    print(f"Assistant: {response}")
        except KeyboardInterrupt:
            break

if __name__ == "__main__":
    main()


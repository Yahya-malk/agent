from prompt_toolkit import prompt
from dotenv import load_dotenv
import os
import chromadb
import nltk
from chromadb.utils import embedding_functions
default_ef = embedding_functions.DefaultEmbeddingFunction()
####nltksetup#######

def setup_nltk():
    try:
        nltk.data.find('tokenizers/punkt_tab')
    except LookupError:
        nltk.download('punkt_tab')
        nltk.download('punkt')
        nltk.download('stopwords')

setup_nltk()

################



RAG='./scripts/rag/rag.txt'
content=[RAG]
class Rag :
    def __init__(self,content=[],client_path=None ):    #content list of texts
        self.collections={}

        self.mem=content
        self.rag=''
        self.client=chromadb.Client()
    def prompt(self,input,get_answer):
        if self.collections :
            name=list(self.collections.keys())[0]
            collection=self.client.get_collection('session_'+name)
            result=collection.query(query_texts=[input],n_results=5)
            text_r=result['documents'][0][0]
            prompt=text_r+input
        else :
            prompt=self.rag+input
        answer=get_answer(prompt)
        self.rag+=input+answer

        if self.collections :
            id=self.collections[name]
            collection.add(documents=[input+answer],ids=[f'{id+1}']) 
            self.collections[name]+=1
        return answer
    def load_session(self,name):
        with open(f'memory/session_{name}.txt','r') as f :
            content=f.read()
            self.rag+=content
        collection=self.client.create_collection(f'session_{name}',embedding_function=default_ef)
        chunks=Rag.chunker(self.rag)
        id=0
        for chunk in chunks :
            collection.add(documents=chunk,ids=[f'{id}'])
            id+=1
        self.collections[name]=id
        print(name)
    def chunker(text):
        sentences=nltk.sent_tokenize(text)
        n=len(sentences)
        r=n%6
        paragraphs=["".join(sentences[i:i+6])for i in range(0,len(sentences)-6,2)] + [''.join(sentences[n-r:n])]

        return paragraphs

    def load(self,i):
        with open(self.mem[i],'r') as f:
            text=f.read()
        self.rag+=text

   # def load_session(name):

    def save_session(self,name):
        os.makedirs('memory', exist_ok=True)
        with open(f'memory/session_{name}.txt','w') as f:

            f.write(self.rag)
        print(name)
        print('succes')

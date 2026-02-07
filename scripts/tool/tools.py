import sys 
import json

def write_text(path,text):
    with open(path,'w') as f :
        f.write(text)
def append_text(path,text):
    with open(path,'a') as f :
        f.write(text +'\n')
if __name__ == '__main__' :
    tool_call=json.loads(sys.argv[1])
    result = globals()[tool_call["tool"]](**tool_call["args"])
    print(result)

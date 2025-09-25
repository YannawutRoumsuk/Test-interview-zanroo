from flask import Flask, request, jsonify

app = Flask(__name__)


def hightlight_word (word_list,conv) : 
    
    
    for word in word_list : 
        conv = conv.replace(word,f"<strong>{word}</strong>")
    return conv
    
# input1 = ["simply","the"]
# input2 = "Lorem Ipsum is simply dummy text of the printing and typesetting industry"
# print(hightlight_word(input1,input2))

@app.route("/",method=['POST'])
def highlight():
    data = request.json
    words = data.get("word_list",[])
    conv = data.get("conv","")
    result = hightlight_word(words,conv)
    return jsonify(result)


if __name__ =="__main__":
    app.run(debug=True)

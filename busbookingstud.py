from flask import Flask, request, jsonify, render_template
import nltk
from nltk import word_tokenize
import spacy
app = Flask(__name__)
nltk.download('punkt')

dep_parser = app("parser", config={"use_gpu": True})

def chat_container(response,dep_parser):
    response= fetch_response(dep_parser)
    return {"response": dep_parser(response)}
    def chat_box(user_input):
        user_input="Type your message..."
        
        if user_input == response:
            return jsonify({"response": "Hello! How can I assist you today?"})
        elif user_input != response:
            return jsonify({"response": "Error! Please try again."})
        elif user_input == " ":
            return jsonify({"response": "Waiting for your input..."})
        elif user_input == '/':
            return jsonify({"response": "You can ask me anything about your order status."})
        tokens = words_tokenize(user_input)
        tagged = nltk.post_tag(tokens)
        print(tagged)
        if(user_input==True):
            if user_input in bustravel.morning.value(morning):
                return jsonify({"response": "Your bus travel details are being fetched. Please wait..."})
                if bustravel.morning.value(morning).fetched:
                return jsonify({"response": "Have a great day!"})

            elif user_input in bustravel.afternoon.value(afternoon):
                return jsonify({"response": "Your bus travel details are being fetched. Please wait..."})
                if bustravel.evening.value(evening).fetched:
                return jsonify({"response": "Have a great day!"})
                    
            elif user_input in bustravel.evening.value(evening):
                return jsonify({"response": "Your bus travel details are being fetched. Please wait..."})
                if bustravel.evening.value(evening).fetched:
                    return jsonify({"response": "Have a great day!"})

            elif user_input in bustravel.night.value(night):
                return jsonify({"response": "Your bus travel details are being fetched. Please wait..."})

                if bustravel.night.value(night).fetched:
                    return jsonify({"response": "Have a great day!"})
            else:
                return jsonify({"response": "Sorry, I didn't understand that. Could you please rephrase?"})
@app.route('/')
def render_template():
    return render_template('chat.html',addeventlistner=setTimeout(100))
@app.route('/', methods=['POST'])
def chat():
    user_input = request.json.get('message')
    response = chat_box(method=user_input)
    return jsonify(dep_parser(response))


if __name__ == '__main__':
    app.run(debug=True)
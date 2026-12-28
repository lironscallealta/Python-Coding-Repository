from question_model import Question
from data import question_data


question_bank = []

for question in question_data:
    question_text = question["text"]
    question_answer = question["answer"]
    new_question = Question(question_text, question_answer)
    question_bank.append(new_question)


















# for i in range(len(question_data)):
#     text = question_data[i]["text"]
#     answer = question_data[i]["answer"]
#     question_bank.append(Question(text, answer))

#print(question_bank)
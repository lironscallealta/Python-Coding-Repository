class QuizBrain:

    def __init__(self, q_list) -> None:
        self.question_number = 0
        self.question_list = q_list
        self.score = 0
        self.wrong = 0

    def still_has_questions(self) -> bool:
        return self.question_number < len(self.question_list)

    def next_question(self):

        current_question = self.question_list[self.question_number]
        self.question_number += 1
        input(
            f"Q.{self.question_number}. {current_question.text}(True/False):\n"
        ).capitalize()

        # if user_answer == current_question.answer:
        #     print("You hit it +1")
        #     self.score += 1
        # else:
        #     print("Wrong")
        #     self.wrong += 1

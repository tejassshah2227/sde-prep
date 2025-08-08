from stackoverflow import StackOverflow

stackoverflow = StackOverflow()
tejas = stackoverflow.create_user("tejasshah", "tejas@gmail.com")
sayali = stackoverflow.create_user("sayali", "sayali@gmail.com")

stackoverflow.show_users()

java_question = stackoverflow.ask_question(tejas, "What is constructor in java", "explain constructor", ["java", "oops"])
inheritence_question = stackoverflow.ask_question(sayali, "What is inheritence in java", "explain inheritence", ["java", "oops", "imheritence"])

print("\n Tejas questions")
tejas.show_questions()
#answer = stackoverflow.ask_question()

stackoverflow.answer_question(sayali, java_question, "Constructos is special method ..")
print("\n\n")
stackoverflow.show_users()

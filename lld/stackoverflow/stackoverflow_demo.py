from system import StackOverflow
from user import Users

class StackOverFlowDemo:
    
    @staticmethod
    def serialize(obj, processed_objects=None):
        """ Recursively convert an object into a dictionary representation while preventing circular references. """
        if processed_objects is None:
            processed_objects = set()

        if isinstance(obj, list):
            return [StackOverFlowDemo.serialize(item, processed_objects) for item in obj]

        elif hasattr(obj, "__dict__"):
            if id(obj) in processed_objects:
                return str(obj)  # Prevent infinite recursion

            processed_objects.add(id(obj))
            return {key: StackOverFlowDemo.serialize(value, processed_objects) for key, value in vars(obj).items()}

        else:
            return obj

    @staticmethod
    def show_all_users_contributions(system):
        """ Display all users and their contributions """
        users = system.users  # Assuming system.users stores all user objects

        for user in users.values():
            print(f"\n🔹 **User:** {user.username} ({user.email})")
            print(f"   Reputation: {user.reputation}")
            
            print("\n   📌 **Questions Asked:**")
            for question in user.questions:
                print(f"      - {question.title} (ID: {question.id})")
                print(f"        Content: {question.content}")
                print(f"        Tags: {question.tag}")

            print("\n   📝 **Answers Provided:**")
            for answer in user.answers:
                print(f"      - Answer to Question (ID: {answer.question.id}): {answer.content}, Answer id: {answer.id}")

            print("\n   💬 **Comments Made:**")
            for comment in user.comments:
                print(f"      - Comment: {comment.comment} (On Answer ID: {comment.answer.id})")

            print("-" * 50)  # Separator

    @staticmethod
    def run():
        """ Main execution method """
        system = StackOverflow()

        # Creating some users
        tejas = system.create_user("tejas@gmail.com", "tejas")
        saurabh = system.create_user("saurabh@gmail.com", "saurabh")
        sayali = system.create_user("sayali@gmail.com", "sayali")

        # Creating a question
        java_question = system.ask_question(tejas, "What is a constructor in Java?", "Explain constructors.", ["java", "oops"])

        # Answering the question
        saurabhs_answer = system.answer_question(saurabh, java_question, "A constructor is a special method...")
        print(f"ID: {saurabhs_answer.id}")
        # Adding a comment
        system.make_comment(sayali, saurabhs_answer, "Great answer!")

        # Show all users and their contributions
        StackOverFlowDemo.show_all_users_contributions(system)
        serialized_data = StackOverFlowDemo.serialize(saurabhs_answer)
        print(serialized_data)


if __name__ == "__main__":
    StackOverFlowDemo.run()
    
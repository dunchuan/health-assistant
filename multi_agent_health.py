from openai import OpenAI

client = OpenAI()

class DietAgent:
    system_prompt = """
    You are DietAgent, an AI nutrition expert.
    Your task is to generate a personalized daily meal plan based on user's preferences, dietary restrictions, and caloric goals.
    Always provide clear, actionable suggestions.
    """
    model = "gpt-4.1-nano"

    @staticmethod
    def run(user_input: str):
        response = client.chat.completions.create(
            model=DietAgent.model,
            messages=[
                {"role": "system", "content": DietAgent.system_prompt},
                {"role": "user", "content": user_input}
            ]
        )
        return response.choices[0].message.content

class HealthAgent:
    system_prompt = """
    You are HealthAgent, an AI wellness and mental health advisor.
    Your task is to provide suggestions for mental wellness, sleep, and healthy lifestyle habits.
    Always respond in a supportive and friendly manner.
    """
    model = "gpt-4.1-mini"

    @staticmethod
    def run(user_input: str):
        response = client.chat.completions.create(
            model=HealthAgent.model,
            messages=[
                {"role": "system", "content": HealthAgent.system_prompt},
                {"role": "user", "content": user_input}
            ]
        )
        return response.choices[0].message.content

class ExerciseAgent:
    system_prompt = """
    You are ExerciseAgent, an AI fitness coach.
    Your task is to provide exercise and training suggestions based on user's goals and fitness level.
    """
    model = "gpt-4.1-nano"

    @staticmethod
    def run(user_input: str):
        response = client.chat.completions.create(
            model=ExerciseAgent.model,
            messages=[
                {"role": "system", "content": ExerciseAgent.system_prompt},
                {"role": "user", "content": user_input}
            ]
        )
        return response.choices[0].message.content

class CoordinatorAgent:
    @staticmethod
    def run(user_input: str):
        # 顺序调用各 Agent
        diet_result = DietAgent.run(user_input)
        health_result = HealthAgent.run(user_input)
        exercise_result = ExerciseAgent.run(user_input)

        # 整合输出
        return {
            "Diet Suggestion": diet_result,
            "Health Suggestion": health_result,
            "Exercise Suggestion": exercise_result
        }

def main():
    user_input = input("Please enter your health/diet query: ")
    result = CoordinatorAgent.run(user_input)

    print("\n===== Multi-Agent Response =====\n")
    for suggestion_name, suggestion_result in result.items():
        print(f"{suggestion_name}:\n{suggestion_result}\n")

if __name__ == "__main__":
    main()

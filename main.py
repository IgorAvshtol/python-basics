from exceptions import OllamaError
from ollama_client import OllamaClient
from promts import show_analysis
from schemas import TicketAnalysis


def main() -> None:
    test_cases = [
        {
            "question": "Деньги списались, но заказ не оплачен",
            "expected_category": "payment",
            "expected_priority": "high",
        },
        {
            "question": "Не могу войти в личный кабинет",
            "expected_category": "authorization",
            "expected_priority": "medium",
        },
        {
            "question": "Как изменить язык интерфейса?",
            "expected_category": "other",
            "expected_priority": "low",
        },
    ]

    try:
        with OllamaClient() as client:
            accuracy_correct = 0
            for case in test_cases:
                question = case["question"]

                result = client.send_request(
                    client.build_classification_prompt(question),
                    response_schema=TicketAnalysis.model_json_schema(),
                )
                analysis = TicketAnalysis.model_validate_json(
                    result.message.content,
                )
                category_correct = (
                    analysis.category == case["expected_category"]
                )

                priority_correct = (
                    analysis.priority == case["expected_priority"]
                )
                total_analysis_correct = category_correct and priority_correct

                if total_analysis_correct:
                    accuracy_correct += 1
                show_analysis(question, analysis, total_analysis_correct)
            print(f"{accuracy_correct / len(test_cases) * 100:.1f}%")
            print(f"Пройдено тестов: {accuracy_correct} из {len(test_cases)}")
    except OllamaError as error:
        print(error)


if __name__ == "__main__":
    main()

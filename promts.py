from schemas import TicketAnalysis


def show_analysis(
    question: str,
    classification: TicketAnalysis,
    total_analysis_correct: bool,
) -> None:
    print(
        f"Обращение: {question}\n"
        f"Категория: {classification.category}\n"
        f"Приоритет: {classification.priority}\n"
        f"Тест: {'SUCCESS' if total_analysis_correct else 'FAIL'}\n",
    )

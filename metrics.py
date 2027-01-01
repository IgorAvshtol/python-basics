from schemas import ChatResponse, TicketAnalysis


def print_response(results: list[ChatResponse]) -> None:
    for index, result in enumerate(results):
        generation_seconds = result.eval_duration / 1_000_000_000
        output_tokens = result.eval_count
        speed = output_tokens / generation_seconds if generation_seconds else 0
        print(
            f"Результат №: {index + 1}\n"
            f"Модель: {result.model}\n"
            f"Ответ: {result.message.content}\n"
            f"Входные токены: {result.prompt_eval_count}\n"
            f"Выходные токены: {output_tokens}\n"
            f"Общее время: {result.total_duration / 1_000_000_000:.2f} с\n"
            f"Время загрузки: {result.load_duration / 1_000_000_000:.2f} с\n"
            f"Время генерации: {generation_seconds:.2f} с\n"
            f"Скорость генерации: {speed:.2f} токенов/с",
        )

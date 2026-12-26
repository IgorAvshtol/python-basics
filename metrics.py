def print_response(results: list[dict]) -> None:
    for index, result in enumerate(results):
        generation_seconds = result.get("eval_duration", 0) / 1_000_000_000
        output_tokens = result.get("eval_count", 0)
        speed = output_tokens / generation_seconds if generation_seconds else 0
        print(
            f"Результат №: {index + 1}\n"
            f"Модель: {result.get('model')}\n"
            f"Ответ: {result.get('message', {}).get('content')}\n"
            f"Входные токены: {result.get('prompt_eval_count')}\n"
            f"Выходные токены: {output_tokens}\n"
            f"Общее время: {result.get('total_duration', 0) / 1_000_000_000:.2f} с\n"
            f"Время загрузки: {result.get('load_duration', 0) / 1_000_000_000:.2f} с\n"
            f"Время генерации: {generation_seconds:.2f} с\n"
            f"Скорость генерации: {speed:.2f} токенов/с",
        )

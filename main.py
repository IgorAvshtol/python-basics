from exceptions import OllamaError
from ollama_client import OllamaClient
from metrics import print_response


def main() -> None:
    question = "Что такое Docker?Ответь одним предложением"

    try:
        with OllamaClient() as client:
            results = [
                client.send_request(question)
                for _ in range(2)
            ]

        print_response(results)

    except OllamaError as error:
        print(error)


if __name__ == "__main__":
    main()

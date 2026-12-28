from config import MODEL_NAME, TEMPERATURE, OLLAMA_URL, REQUEST_TIMEOUT
import httpx
from json import JSONDecodeError

from exceptions import (
    OllamaConnectionError,
    OllamaTimeoutError,
    OllamaHTTPError,
    OllamaRequestError, OllamaResponseError,
)
from schemas import ChatRequest, ModelOptions, Message, ChatResponse


class OllamaClient:
    def __init__(
        self,
        url: str = OLLAMA_URL,
        model: str = MODEL_NAME,
        temperature: float = TEMPERATURE,
        timeout: float = REQUEST_TIMEOUT,
    ):
        self.url = url
        self.model = model
        self.temperature = temperature
        self.timeout = timeout
        self._client = httpx.Client(timeout=timeout)

    def close(self):
        self._client.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()

    def build_payload(self, question: str) -> ChatRequest:
        return ChatRequest(
            model=self.model,
            messages=[
                Message(role="user", content=question),
            ],
            options=ModelOptions(temperature=self.temperature),
            stream=False,
        )

    def send_request(
        self,
        question: str,
    ) -> ChatResponse:

        payload = self.build_payload(question)

        try:
            r = self._client.post(
                self.url,
                json=payload.model_dump(),
                timeout=self.timeout,
            )
            r.raise_for_status()
            result = ChatResponse.model_validate(r.json())
        except httpx.ConnectError as error:
            raise OllamaConnectionError(
                "Не удалось подключиться к Ollama",
            ) from error
        except httpx.TimeoutException as error:
            raise OllamaTimeoutError(
                "Превышено время ожидания ответа модели",
            ) from error
        except httpx.HTTPStatusError as error:
            raise OllamaHTTPError(
                "Ошибка HTTP: {}".format(error.response.status_code),
            ) from error
        except httpx.RequestError as error:
            raise OllamaRequestError(
                "Произошла сетевая ошибка",
            ) from error
        except JSONDecodeError as error:
            raise OllamaResponseError(
                "Неверный формат",
            ) from error
        return result
